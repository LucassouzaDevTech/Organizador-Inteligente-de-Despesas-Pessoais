#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
from datetime import datetime
from expense_manager import ExpenseManager
from chart_generator import ChartGenerator
from report_generator import ReportGenerator

class ExpenseApp:
    def __init__(self):
        self.manager = ExpenseManager()
        self.chart_gen = ChartGenerator()
        self.report_gen = ReportGenerator()
    
    def mostrar_menu_principal(self):
        """Exibe o menu principal do sistema"""
        print("\n" + "="*50)
        print("💰 ORGANIZADOR DE DESPESAS PESSOAIS")
        print("="*50)
        print("1. 📝 Adicionar Despesa")
        print("2. 📊 Ver Resumo do Mês")
        print("3. ⚠️  Ver Alertas")
        print("4. 📈 Gerar Gráficos")
        print("5. 📋 Gerar Relatório")
        print("6. ⚙️  Configurações")
        print("7. 📚 Listar Despesas")
        print("8. 🗑️  Excluir Despesa")
        print("0. 🚪 Sair")
        print("-"*50)
    
    def adicionar_despesa(self):
        """Interface para adicionar nova despesa"""
        print("\n📝 ADICIONAR NOVA DESPESA")
        print("-" * 30)
        
        # Mostrar categorias disponíveis
        categorias = self.manager.db.obter_categorias()
        print("Categorias disponíveis:")
        for i, (cat_id, nome, limite) in enumerate(categorias, 1):
            print(f"   {i}. {nome} (Limite: R$ {limite:.2f})")
        
        try:
            # Obter dados da despesa
            descricao = input("\nDescrição da despesa: ").strip()
            if not descricao:
                print("❌ Descrição não pode estar vazia!")
                return
            
            valor = float(input("Valor (R$): "))
            if valor <= 0:
                print("❌ Valor deve ser positivo!")
                return
            
            cat_num = int(input("Número da categoria: "))
            if cat_num < 1 or cat_num > len(categorias):
                print("❌ Categoria inválida!")
                return
            
            categoria_nome = categorias[cat_num - 1][1]
            
            # Data (opcional)
            data_input = input("Data (dd/mm/aaaa) ou ENTER para hoje: ").strip()
            data = None
            if data_input:
                try:
                    data_obj = datetime.strptime(data_input, "%d/%m/%Y")
                    data = data_obj.strftime("%Y-%m-%d")
                except ValueError:
                    print("❌ Formato de data inválido! Usando data atual.")
            
            # Adicionar despesa
            if self.manager.adicionar_despesa(descricao, valor, categoria_nome, data):
                print(f"✅ Despesa adicionada com sucesso!")
                print(f"   {descricao} - R$ {valor:.2f} ({categoria_nome})")
            else:
                print("❌ Erro ao adicionar despesa!")
        
        except ValueError:
            print("❌ Valor inválido! Digite apenas números.")
        except Exception as e:
            print(f"❌ Erro: {e}")
    
    def ver_resumo_mes(self):
        """Exibe resumo do mês atual ou especificado"""
        print("\n📊 RESUMO MENSAL")
        print("-" * 30)
        
        # Opção de escolher mês/ano
        escolha = input("Ver mês atual? (s/n): ").lower().strip()
        
        ano, mes = datetime.now().year, datetime.now().month
        
        if escolha != 's':
            try:
                mes = int(input("Mês (1-12): "))
                ano = int(input("Ano: "))
                
                if mes < 1 or mes > 12:
                    print("❌ Mês inválido!")
                    return
            except ValueError:
                print("❌ Valores inválidos!")
                return
        
        resumo = self.manager.obter_resumo_mensal(ano, mes)
        alertas = self.manager.verificar_alertas(ano, mes)
        dicas = self.manager.gerar_dicas_economia(resumo)
        
        self.report_gen.gerar_relatorio_console(resumo, alertas, dicas)
    
    def ver_alertas(self):
        """Exibe alertas de gastos"""
        print("\n⚠️  ALERTAS DE GASTOS")
        print("-" * 30)
        
        alertas = self.manager.verificar_alertas()
        
        if not alertas:
            print("✅ Nenhum alerta! Seus gastos estão sob controle.")
        else:
            for alerta in alertas:
                emoji = "🔴" if alerta['tipo'] == 'CRÍTICO' else "🟡"
                print(f"{emoji} {alerta['categoria']}")
                print(f"   Usado: {alerta['percentual']:.1f}% do limite")
                print(f"   Gasto: R$ {alerta['gasto']:.2f} de R$ {alerta['limite']:.2f}")
                if alerta['restante'] < 0:
                    print(f"   ⚠️ Estouro: R$ {abs(alerta['restante']):.2f}")
                else:
                    print(f"   Restante: R$ {alerta['restante']:.2f}")
                print()
    
    def gerar_graficos(self):
        """Interface para gerar gráficos"""
        print("\n📈 GERAR GRÁFICOS")
        print("-" * 30)
        print("1. 🥧 Gráfico de Pizza (Distribuição de Gastos)")
        print("2. 📊 Gráfico de Barras (Gastos vs Limites)")
        print("3. 📈 Evolução Mensal de Categoria")
        print("4. 🎯 Dashboard Completo")
        print("0. Voltar")
        
        try:
            opcao = int(input("\nEscolha uma opção: "))
            
            if opcao == 0:
                return
            
            # Obter mês/ano
            mes = int(input("Mês (1-12): ") or datetime.now().month)
            ano = int(input("Ano: ") or datetime.now().year)
            
            resumo = self.manager.obter_resumo_mensal(ano, mes)
            
            # Criar diretório para gráficos se não existir
            os.makedirs("graficos", exist_ok=True)
            
            if opcao == 1:
                arquivo = f"graficos/pizza_{ano}_{mes:02d}.png"
                self.chart_gen.criar_grafico_pizza_gastos(
                    resumo['gastos_por_categoria'], mes, ano, arquivo
                )
            
            elif opcao == 2:
                arquivo = f"graficos/barras_{ano}_{mes:02d}.png"
                self.chart_gen.criar_grafico_barras_comparativo(
                    resumo['gastos_por_categoria'], mes, ano, arquivo
                )
            
            elif opcao == 3:
                categorias = self.manager.db.obter_categorias()
                print("\nCategorias disponíveis:")
                for i, (cat_id, nome, limite) in enumerate(categorias, 1):
                    print(f"   {i}. {nome}")
                
                cat_num = int(input("Escolha a categoria: "))
                if 1 <= cat_num <= len(categorias):
                    categoria_nome = categorias[cat_num - 1][1]
                    stats = self.manager.obter_estatisticas_categoria(categoria_nome)
                    
                    if stats:
                        arquivo = f"graficos/evolucao_{categoria_nome.lower().replace(' ', '_')}.png"
                        self.chart_gen.criar_grafico_evolucao_mensal(stats, arquivo)
                    else:
                        print("❌ Dados insuficientes para esta categoria!")
                else:
                    print("❌ Categoria inválida!")
            
            elif opcao == 4:
                arquivo = f"graficos/dashboard_{ano}_{mes:02d}.png"
                self.chart_gen.criar_dashboard_completo(resumo, arquivo)
        
        except ValueError:
            print("❌ Opção inválida!")
        except Exception as e:
            print(f"❌ Erro: {e}")
    
    def gerar_relatorio(self):
        """Interface para gerar relatórios"""
        print("\n📋 GERAR RELATÓRIO")
        print("-" * 30)
        print("1. 📺 Exibir no Console")
        print("2. 📄 Salvar em TXT")
        print("3. 🌐 Salvar em HTML")
        print("0. Voltar")
        
        try:
            opcao = int(input("\nEscolha uma opção: "))
            
            if opcao == 0:
                return
            
            # Obter mês/ano
            mes = int(input("Mês (1-12): ") or datetime.now().month)
            ano = int(input("Ano: ") or datetime.now().year)
            
            resumo = self.manager.obter_resumo_mensal(ano, mes)
            alertas = self.manager.verificar_alertas(ano, mes)
            dicas = self.manager.gerar_dicas_economia(resumo)
            
            if opcao == 1:
                self.report_gen.gerar_relatorio_console(resumo, alertas, dicas)
            
            elif opcao == 2:
                # Criar diretório para relatórios se não existir
                os.makedirs("relatorios", exist_ok=True)
                arquivo = f"relatorios/relatorio_{ano}_{mes:02d}.txt"
                self.report_gen.gerar_relatorio_txt(resumo, alertas, dicas, arquivo)
                print(f"✅ Relatório salvo em: {arquivo}")
            
            elif opcao == 3:
                os.makedirs("relatorios", exist_ok=True)
                arquivo = f"relatorios/relatorio_{ano}_{mes:02d}.html"
                self.report_gen.gerar_relatorio_html(resumo, alertas, dicas, arquivo)
                print(f"✅ Relatório HTML salvo em: {arquivo}")
                print("💡 Abra o arquivo no navegador para visualizar!")
        
        except ValueError:
            print("❌ Opção inválida!")
        except Exception as e:
            print(f"❌ Erro: {e}")
    
    def configuracoes(self):
        """Menu de configurações"""
        print("\n⚙️ CONFIGURAÇÕES")
        print("-" * 30)
        print("1. 💰 Alterar Limites de Categoria")
        print("2. 📊 Ver Estatísticas por Categoria")
        print("3. 🗄️ Backup do Banco de Dados")
        print("0. Voltar")
        
        try:
            opcao = int(input("\nEscolha uma opção: "))
            
            if opcao == 1:
                self.alterar_limites()
            elif opcao == 2:
                self.ver_estatisticas()
            elif opcao == 3:
                self.fazer_backup()
        
        except ValueError:
            print("❌ Opção inválida!")
    
    def alterar_limites(self):
        """Altera limites das categorias"""
        categorias = self.manager.db.obter_categorias()
        
        print("\nCategorias atuais:")
        for i, (cat_id, nome, limite) in enumerate(categorias, 1):
            print(f"   {i}. {nome}: R$ {limite:.2f}")
        
        try:
            cat_num = int(input("\nEscolha a categoria para alterar: "))
            if 1 <= cat_num <= len(categorias):
                cat_id, nome, limite_atual = categorias[cat_num - 1]
                
                print(f"\nCategoria: {nome}")
                print(f"Limite atual: R$ {limite_atual:.2f}")
                
                novo_limite = float(input("Novo limite (R$): "))
                if novo_limite >= 0:
                    if self.manager.db.atualizar_limite_categoria(cat_id, novo_limite):
                        print(f"✅ Limite atualizado para R$ {novo_limite:.2f}")
                    else:
                        print("❌ Erro ao atualizar limite!")
                else:
                    print("❌ Limite deve ser positivo!")
            else:
                print("❌ Categoria inválida!")
        
        except ValueError:
            print("❌ Valor inválido!")
    
    def ver_estatisticas(self):
        """Mostra estatísticas por categoria"""
        categorias = self.manager.db.obter_categorias()
        
        print("\nEscolha uma categoria:")
        for i, (cat_id, nome, limite) in enumerate(categorias, 1):
            print(f"   {i}. {nome}")
        
        try:
            cat_num = int(input("\nNúmero da categoria: "))
            if 1 <= cat_num <= len(categorias):
                categoria_nome = categorias[cat_num - 1][1]
                stats = self.manager.obter_estatisticas_categoria(categoria_nome)
                
                if stats:
                    print(f"\n📊 ESTATÍSTICAS - {stats['categoria']}")
                    print("-" * 40)
                    print(f"Média mensal: R$ {stats['media']:.2f}")
                    print(f"Maior gasto: R$ {stats['maior_gasto']:.2f}")
                    print(f"Menor gasto: R$ {stats['menor_gasto']:.2f}")
                    
                    print("\nHistórico dos últimos 6 meses:")
                    for gasto in stats['gastos_mensais']:
                        print(f"   {gasto['mes']:02d}/{gasto['ano']}: R$ {gasto['gasto']:.2f}")
                else:
                    print("❌ Dados insuficientes para esta categoria!")
            else:
                print("❌ Categoria inválida!")
        
        except ValueError:
            print("❌ Opção inválida!")
    
    def fazer_backup(self):
        """Faz backup do banco de dados"""
        import shutil
        from datetime import datetime
        
        try:
            backup_nome = f"backup_despesas_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
            shutil.copy2("despesas.db", backup_nome)
            print(f"✅ Backup criado: {backup_nome}")
        except Exception as e:
            print(f"❌ Erro ao criar backup: {e}")
    
    def listar_despesas(self):
        """Lista despesas do mês"""
        print("\n📚 DESPESAS DO MÊS")
        print("-" * 30)
        
        try:
            mes = int(input("Mês (1-12) ou ENTER para atual: ") or datetime.now().month)
            ano = int(input("Ano ou ENTER para atual: ") or datetime.now().year)
            
            despesas = self.manager.db.obter_despesas_mes(ano, mes)
            
            if not despesas:
                print("Nenhuma despesa encontrada para este período.")
                return
            
            print(f"\nDespesas de {mes:02d}/{ano}:")
            print("-" * 60)
            print(f"{'ID':<4} | {'Data':<10} | {'Categoria':<12} | {'Valor':<10} | Descrição")
            print("-" * 60)
            
            total = 0
            for despesa_id, descricao, valor, categoria, data in despesas:
                data_formatada = datetime.strptime(data, '%Y-%m-%d').strftime('%d/%m')
                print(f"{despesa_id:<4} | {data_formatada:<10} | {categoria:<12} | R$ {valor:>7.2f} | {descricao}")
                total += valor
            
            print("-" * 60)
            print(f"Total: R$ {total:.2f} | Quantidade: {len(despesas)} despesas")
        
        except ValueError:
            print("❌ Valores inválidos!")
    
    def excluir_despesa(self):
        """Exclui uma despesa específica"""
        print("\n🗑️ EXCLUIR DESPESA")
        print("-" * 30)
        
        # Primeiro listar despesas recentes
        mes_atual = datetime.now().month
        ano_atual = datetime.now().year
        despesas = self.manager.db.obter_despesas_mes(ano_atual, mes_atual)
        
        if not despesas:
            print("Nenhuma despesa encontrada no mês atual.")
            return
        
        print("Despesas do mês atual:")
        print("-" * 60)
        print(f"{'ID':<4} | {'Data':<10} | {'Categoria':<12} | {'Valor':<10} | Descrição")
        print("-" * 60)
        
        for despesa_id, descricao, valor, categoria, data in despesas[:20]:  # Mostrar apenas 20
            data_formatada = datetime.strptime(data, '%Y-%m-%d').strftime('%d/%m')
            print(f"{despesa_id:<4} | {data_formatada:<10} | {categoria:<12} | R$ {valor:>7.2f} | {descricao}")
        
        try:
            despesa_id = int(input("\nDigite o ID da despesa para excluir: "))
            
            # Verificar se a despesa existe
            despesa_encontrada = None
            for desp in despesas:
                if desp[0] == despesa_id:
                    despesa_encontrada = desp
                    break
            
            if despesa_encontrada:
                print(f"\nDespesa selecionada:")
                print(f"ID: {despesa_encontrada[0]}")
                print(f"Descrição: {despesa_encontrada[1]}")
                print(f"Valor: R$ {despesa_encontrada[2]:.2f}")
                print(f"Categoria: {despesa_encontrada[3]}")
                print(f"Data: {despesa_encontrada[4]}")
                
                confirmacao = input("\n⚠️ Tem certeza que deseja excluir? (s/n): ").lower().strip()
                
                if confirmacao == 's':
                    if self.manager.db.excluir_despesa(despesa_id):
                        print("✅ Despesa excluída com sucesso!")
                    else:
                        print("❌ Erro ao excluir despesa!")
                else:
                    print("Operação cancelada.")
            else:
                print("❌ Despesa não encontrada!")
        
        except ValueError:
            print("❌ ID inválido!")
        except Exception as e:
            print(f"❌ Erro: {e}")
    
    def executar(self):
        """Executa o loop principal da aplicação"""
        print("🎉 Bem-vindo ao Organizador de Despesas Pessoais!")
        print("💡 Dica: Mantenha seus gastos organizados e atinja suas metas financeiras!")
        
        while True:
            try:
                self.mostrar_menu_principal()
                opcao = input("Digite sua opção: ").strip()
                
                if opcao == '1':
                    self.adicionar_despesa()
                elif opcao == '2':
                    self.ver_resumo_mes()
                elif opcao == '3':
                    self.ver_alertas()
                elif opcao == '4':
                    self.gerar_graficos()
                elif opcao == '5':
                    self.gerar_relatorio()
                elif opcao == '6':
                    self.configuracoes()
                elif opcao == '7':
                    self.listar_despesas()
                elif opcao == '8':
                    self.excluir_despesa()
                elif opcao == '0':
                    print("\n👋 Obrigado por usar o Organizador de Despesas!")
                    print("💰 Continue cuidando bem das suas finanças!")
                    break
                else:
                    print("❌ Opção inválida! Tente novamente.")
                
                input("\nPressione ENTER para continuar...")
            
            except KeyboardInterrupt:
                print("\n\n👋 Saindo do programa...")
                break
            except Exception as e:
                print(f"❌ Erro inesperado: {e}")
                print("Por favor, tente novamente ou reinicie o programa.")

def main():
    """Função principal"""
    try:
        # Verificar dependências
        try:
            import matplotlib.pyplot as plt
        except ImportError:
            print("❌ Erro: matplotlib não está instalado!")
            print("💡 Instale com: pip install matplotlib")
            return
        
        try:
            import sqlite3
        except ImportError:
            print("❌ Erro: sqlite3 não está disponível!")
            return
        
        # Inicializar aplicação
        app = ExpenseApp()
        app.executar()
    
    except Exception as e:
        print(f"❌ Erro fatal: {e}")
        print("Por favor, verifique a instalação e tente novamente.")

if __name__ == "__main__":
    main()
   # main.py

from expense_manager import ExpenseManager

print("🚀 Iniciando interface CLI...\n")

manager = ExpenseManager()

while True:
    print("1 - Adicionar despesa")
    print("2 - Listar despesas")
    print("3 - Total por categoria")
    print("4 - Total geral")
    print("5 - Gerar gráfico de despesas")
    print("0 - Sair")
    escolha = input("Escolha uma opção: ")

    if escolha == '1':
        try:
            valor = float(input("Digite o valor da despesa: R$ "))
            categoria = input("Digite a categoria (ex: alimentação, transporte): ")
            data = input("Data (opcional): ")
            manager.adicionar_despesa(valor, categoria, data)
            print("✅ Despesa adicionada com sucesso!\n")
        except:
            print("❌ Valor inválido.\n")

    elif escolha == '2':
        despesas = manager.listar_despesas()
        print("📋 Lista de Despesas:")
        for d in despesas:
            print(f"R$ {d['valor']} - {d['categoria']} - {d['data']}")
        print()

    elif escolha == '3':
        totais = manager.total_por_categoria()
        print("📊 Total por Categoria:")
        for cat, total in totais.items():
            print(f"{cat}: R$ {total}")
        print()

    elif escolha == '4':
        print(f"💰 Total geral: R$ {manager.total_geral()}\n")

    elif escolha == '5':
        try:
            from chart_generator import ChartGenerator
            totais = manager.total_por_categoria()
            grafico = ChartGenerator(totais)
            grafico.gerar_pizza()
        except Exception as e:
            print("❌ Erro ao gerar gráfico:", e)

    elif escolha == '0':
        print("Encerrando o programa. Até logo!")
        break

    else:
        print("Opção inválida. Tente novamente.\n")
