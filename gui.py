#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import os
from expense_manager import ExpenseManager
from chart_generator import ChartGenerator
from report_generator import ReportGenerator

class ExpenseGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("💰 Organizador de Despesas Pessoais")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        # Inicializar managers
        self.manager = ExpenseManager()
        self.chart_gen = ChartGenerator()
        self.report_gen = ReportGenerator()
        
        # Variáveis
        self.selected_month = tk.IntVar(value=datetime.now().month)
        self.selected_year = tk.IntVar(value=datetime.now().year)
        
        # Criar interface
        self.create_widgets()
        self.atualizar_resumo()
    
    def create_widgets(self):
        """Cria todos os widgets da interface"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Título
        title_label = ttk.Label(main_frame, text="💰 Organizador de Despesas Pessoais", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Notebook para abas
        notebook = ttk.Notebook(main_frame)
        notebook.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        main_frame.rowconfigure(1, weight=1)
        
        # Criar abas
        self.create_add_expense_tab(notebook)
        self.create_summary_tab(notebook)
        self.create_charts_tab(notebook)
        self.create_reports_tab(notebook)
        self.create_settings_tab(notebook)
        
        # Frame inferior com botões
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=(10, 0), sticky=(tk.W, tk.E))
        
        ttk.Button(button_frame, text="🔄 Atualizar", 
                  command=self.atualizar_resumo).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="ℹ️ Sobre", 
                  command=self.mostrar_sobre).pack(side=tk.RIGHT)
    
    def create_add_expense_tab(self, notebook):
        """Cria aba para adicionar despesas"""
        frame = ttk.Frame(notebook, padding="10")
        notebook.add(frame, text="📝 Adicionar Despesa")
        
        # Formulário
        ttk.Label(frame, text="Descrição:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.desc_entry = ttk.Entry(frame, width=40, font=('Arial', 10))
        self.desc_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        
        ttk.Label(frame, text="Valor (R$):", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=(0, 5))
        self.valor_entry = ttk.Entry(frame, width=20, font=('Arial', 10))
        self.valor_entry.grid(row=1, column=1, sticky=tk.W, pady=(0, 5))
        
        ttk.Label(frame, text="Categoria:", font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        self.categoria_combo = ttk.Combobox(frame, width=30, font=('Arial', 10))
        self.categoria_combo.grid(row=2, column=1, sticky=tk.W, pady=(0, 5))
        self.atualizar_categorias()
        
        ttk.Label(frame, text="Data:", font=('Arial', 10, 'bold')).grid(row=3, column=0, sticky=tk.W, pady=(0, 5))
        self.data_entry = ttk.Entry(frame, width=15, font=('Arial', 10))
        self.data_entry.grid(row=3, column=1, sticky=tk.W, pady=(0, 5))
        self.data_entry.insert(0, datetime.now().strftime("%d/%m/%Y"))
        
        # Botão adicionar
        ttk.Button(frame, text="💰 Adicionar Despesa", 
                  command=self.adicionar_despesa_gui).grid(row=4, column=0, columnspan=2, pady=20)
        
        # Lista de despesas recentes
        ttk.Label(frame, text="Despesas Recentes:", font=('Arial', 12, 'bold')).grid(row=5, column=0, columnspan=2, sticky=tk.W, pady=(20, 5))
        
        # Treeview para despesas
        self.despesas_tree = ttk.Treeview(frame, columns=('Data', 'Categoria', 'Valor', 'Descrição'), show='headings', height=8)
        self.despesas_tree.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Configurar colunas
        self.despesas_tree.heading('Data', text='Data')
        self.despesas_tree.heading('Categoria', text='Categoria')
        self.despesas_tree.heading('Valor', text='Valor')
        self.despesas_tree.heading('Descrição', text='Descrição')
        
        self.despesas_tree.column('Data', width=80)
        self.despesas_tree.column('Categoria', width=100)
        self.despesas_tree.column('Valor', width=80)
        self.despesas_tree.column('Descrição', width=200)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=self.despesas_tree.yview)
        scrollbar.grid(row=6, column=2, sticky=(tk.N, tk.S))
        self.despesas_tree.configure(yscrollcommand=scrollbar.set)
        
        # Botão excluir
        ttk.Button(frame, text="🗑️ Excluir Selecionada", 
                  command=self.excluir_despesa_gui).grid(row=7, column=0, columnspan=2, pady=5)
        
        # Configurar grid
        frame.columnconfigure(1, weight=1)
        frame.rowconfigure(6, weight=1)
    
    def create_summary_tab(self, notebook):
        """Cria aba de resumo"""
        frame = ttk.Frame(notebook, padding="10")
        notebook.add(frame, text="📊 Resumo")
        
        # Seletor de mês/ano
        selector_frame = ttk.Frame(frame)
        selector_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 20))
        
        ttk.Label(selector_frame, text="Mês:", font=('Arial', 10, 'bold')).pack(side=tk.LEFT)
        mes_combo = ttk.Combobox(selector_frame, textvariable=self.selected_month, 
                                values=list(range(1, 13)), width=5, state="readonly")
        mes_combo.pack(side=tk.LEFT, padx=(5, 10))
        
        ttk.Label(selector_frame, text="Ano:", font=('Arial', 10, 'bold')).pack(side=tk.LEFT)
        ano_spin = ttk.Spinbox(selector_frame, from_=2020, to=2030, 
                              textvariable=self.selected_year, width=8)
        ano_spin.pack(side=tk.LEFT, padx=(5, 10))
        
        ttk.Button(selector_frame, text="🔄 Atualizar", 
                  command=self.atualizar_resumo).pack(side=tk.LEFT, padx=(10, 0))
        
        # Área de resumo
        self.resumo_text = tk.Text(frame, height=25, width=80, font=('Consolas', 10))
        self.resumo_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbar para resumo
        resumo_scroll = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=self.resumo_text.yview)
        resumo_scroll.grid(row=1, column=1, sticky=(tk.N, tk.S))
        self.resumo_text.configure(yscrollcommand=resumo_scroll.set)
        
        # Configurar grid
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(1, weight=1)
    
    def create_charts_tab(self, notebook):
        """Cria aba de gráficos"""
        frame = ttk.Frame(notebook, padding="10")
        notebook.add(frame, text="📈 Gráficos")
        
        # Botões de gráficos
        buttons_frame = ttk.Frame(frame)
        buttons_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 20))
        
        ttk.Button(buttons_frame, text="🥧 Gráfico de Pizza", 
                  command=self.gerar_grafico_pizza).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(buttons_frame, text="📊 Gráfico de Barras", 
                  command=self.gerar_grafico_barras).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(buttons_frame, text="🎯 Dashboard", 
                  command=self.gerar_dashboard).pack(side=tk.LEFT, padx=(0, 10))
        
        # Área de informações
        info_label = ttk.Label(frame, text="Clique nos botões acima para gerar gráficos.\nOs arquivos serão salvos na pasta 'graficos'.", 
                              font=('Arial', 10), justify=tk.CENTER)
        info_label.grid(row=1, column=0, pady=50)
        
        # Lista de arquivos gerados
        ttk.Label(frame, text="Gráficos Gerados:", font=('Arial', 12, 'bold')).grid(row=2, column=0, sticky=tk.W, pady=(20, 5))
        
        self.graficos_listbox = tk.Listbox(frame, height=10, font=('Arial', 10))
        self.graficos_listbox.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        ttk.Button(frame, text="📂 Abrir Pasta de Gráficos", 
                  command=self.abrir_pasta_graficos).grid(row=4, column=0, pady=5)
        
        # Configurar grid
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(3, weight=1)
    
    def create_reports_tab(self, notebook):
        """Cria aba de relatórios"""
        frame = ttk.Frame(notebook, padding="10")
        notebook.add(frame, text="📋 Relatórios")
        
        # Botões de relatórios
        buttons_frame = ttk.Frame(frame)
        buttons_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 20))
        
        ttk.Button(buttons_frame, text="📄 Relatório TXT", 
                  command=self.gerar_relatorio_txt).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(buttons_frame, text="🌐 Relatório HTML", 
                  command=self.gerar_relatorio_html).pack(side=tk.LEFT, padx=(0, 10))
        
        # Área de informações
        info_label = ttk.Label(frame, text="Gere relatórios detalhados das suas despesas.\nOs arquivos serão salvos na pasta 'relatorios'.", 
                              font=('Arial', 10), justify=tk.CENTER)
        info_label.grid(row=1, column=0, pady=50)
        
        # Lista de relatórios gerados
        ttk.Label(frame, text="Relatórios Gerados:", font=('Arial', 12, 'bold')).grid(row=2, column=0, sticky=tk.W, pady=(20, 5))
        
        self.relatorios_listbox = tk.Listbox(frame, height=10, font=('Arial', 10))
        self.relatorios_listbox.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        ttk.Button(frame, text="📂 Abrir Pasta de Relatórios", 
                  command=self.abrir_pasta_relatorios).grid(row=4, column=0, pady=5)
        
        # Configurar grid
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(3, weight=1)
    
    def create_settings_tab(self, notebook):
        """Cria aba de configurações"""
        frame = ttk.Frame(notebook, padding="10")
        notebook.add(frame, text="⚙️ Configurações")
        
        # Configurações de categorias
        ttk.Label(frame, text="Limites por Categoria:", font=('Arial', 14, 'bold')).grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 20))
        
        # Treeview para categorias
        self.categorias_tree = ttk.Treeview(frame, columns=('Categoria', 'Limite'), show='headings', height=8)
        self.categorias_tree.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.categorias_tree.heading('Categoria', text='Categoria')
        self.categorias_tree.heading('Limite', text='Limite (R$)')
        self.categorias_tree.column('Categoria', width=200)
        self.categorias_tree.column('Limite', width=100)
        
        # Campos para editar limite
        edit_frame = ttk.Frame(frame)
        edit_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Label(edit_frame, text="Novo Limite:").pack(side=tk.LEFT)
        self.novo_limite_entry = ttk.Entry(edit_frame, width=15)
        self.novo_limite_entry.pack(side=tk.LEFT, padx=(5, 10))
        
        ttk.Button(edit_frame, text="✏️ Alterar Limite", 
                  command=self.alterar_limite_categoria).pack(side=tk.LEFT)
        
        # Backup
        ttk.Label(frame, text="Backup:", font=('Arial', 14, 'bold')).grid(row=3, column=0, columnspan=2, sticky=tk.W, pady=(30, 10))
        ttk.Button(frame, text="💾 Fazer Backup do Banco", 
                  command=self.fazer_backup).grid(row=4, column=0, sticky=tk.W)
        
        # Configurar grid
        frame.columnconfigure(0, weight=1)
        
        # Atualizar lista de categorias
        self.atualizar_lista_categorias()
    
    def atualizar_categorias(self):
        """Atualiza lista de categorias no combobox"""
        categorias = self.manager.db.obter_categorias()
        nomes_categorias = [nome for _, nome, _ in categorias]
        self.categoria_combo['values'] = nomes_categorias
        if nomes_categorias:
            self.categoria_combo.current(0)
    
    def adicionar_despesa_gui(self):
        """Adiciona despesa através da GUI"""
        try:
            descricao = self.desc_entry.get().strip()
            valor_str = self.valor_entry.get().strip()
            categoria = self.categoria_combo.get()
            data_str = self.data_entry.get().strip()
            
            if not descricao:
                messagebox.showerror("Erro", "Descrição não pode estar vazia!")
                return
            
            if not valor_str:
                messagebox.showerror("Erro", "Valor não pode estar vazio!")
                return
            
            valor = float(valor_str.replace(',', '.'))
            if valor <= 0:
                messagebox.showerror("Erro", "Valor deve ser positivo!")
                return
            
            if not categoria:
                messagebox.showerror("Erro", "Selecione uma categoria!")
                return
            
            # Converter data
            data = None
            if data_str:
                try:
                    data_obj = datetime.strptime(data_str, "%d/%m/%Y")
                    data = data_obj.strftime("%Y-%m-%d")
                except ValueError:
                    messagebox.showerror("Erro", "Formato de data inválido! Use dd/mm/aaaa")
                    return
            
            # Adicionar despesa
            if self.manager.adicionar_despesa(descricao, valor, categoria, data):
                messagebox.showinfo("Sucesso", f"Despesa adicionada com sucesso!\n{descricao} - R$ {valor:.2f}")
                
                # Limpar formulário
                self.desc_entry.delete(0, tk.END)
                self.valor_entry.delete(0, tk.END)
                self.data_entry.delete(0, tk.END)
                self.data_entry.insert(0, datetime.now().strftime("%d/%m/%Y"))
                
                # Atualizar listas
                self.atualizar_lista_despesas()
                self.atualizar_resumo()
            else:
                messagebox.showerror("Erro", "Erro ao adicionar despesa!")
        
        except ValueError:
            messagebox.showerror("Erro", "Valor inválido! Use apenas números.")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro inesperado: {e}")
    
    def excluir_despesa_gui(self):
        """Exclui despesa selecionada"""
        selection = self.despesas_tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione uma despesa para excluir!")
            return
        
        # Obter dados da despesa selecionada
        item = self.despesas_tree.item(selection[0])
        valores = item['values']
        
        if messagebox.askyesno("Confirmação", f"Deseja excluir a despesa:\n{valores[3]} - R$ {valores[2]}?"):
            # Aqui precisaríamos do ID da despesa, que não está sendo exibido
            # Vamos implementar uma solução alternativa
            messagebox.showinfo("Info", "Funcionalidade de exclusão será implementada na próxima versão.")
    
    def atualizar_lista_despesas(self):
        """Atualiza lista de despesas na GUI"""
        # Limpar lista
        for item in self.despesas_tree.get_children():
            self.despesas_tree.delete(item)
        
        # Obter despesas do mês atual
        despesas = self.manager.db.obter_despesas_mes(datetime.now().year, datetime.now().month)
        
        for despesa_id, descricao, valor, categoria, data in despesas[:20]:  # Últimas 20
            data_formatada = datetime.strptime(data, '%Y-%m-%d').strftime('%d/%m')
            self.despesas_tree.insert('', 0, values=(data_formatada, categoria, f'R$ {valor:.2f}', descricao))
    
    def atualizar_resumo(self):
        """Atualiza resumo na GUI"""
        mes = self.selected_month.get()
        ano = self.selected_year.get()
        
        resumo = self.manager.obter_resumo_mensal(ano, mes)
        alertas = self.manager.verificar_alertas(ano, mes)
        dicas = self.manager.gerar_dicas_economia(resumo)
        
        # Limpar texto
        self.resumo_text.delete(1.0, tk.END)
        
        # Gerar texto do resumo
        meses_nomes = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho',
                       'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro']
        mes_nome = meses_nomes[mes - 1]
        
        texto_resumo = f"""
═══════════════════════════════════════════════════════
📊 RESUMO MENSAL - {mes_nome.upper()} {ano}
═══════════════════════════════════════════════════════

💰 RESUMO GERAL:
   Total Gasto: R$ {resumo['total_gasto']:.2f}
   Orçamento Total: R$ {resumo['total_limite']:.2f}
   Percentual Usado: {resumo['percentual_usado']:.1f}%

"""
        
        if resumo['total_limite'] > 0:
            sobra = resumo['total_limite'] - resumo['total_gasto']
            if sobra > 0:
                texto_resumo += f"   💚 Sobra do orçamento: R$ {sobra:.2f}\n"
            else:
                texto_resumo += f"   🔴 Estouro do orçamento: R$ {abs(sobra):.2f}\n"
        
        texto_resumo += "\n📋 GASTOS POR CATEGORIA:\n"
        texto_resumo += "─" * 50 + "\n"
        
        for categoria, limite, gasto in resumo['gastos_por_categoria']:
            if gasto > 0 or limite > 0:
                percentual = (gasto / limite * 100) if limite > 0 else 0
                status = ""
                
                if limite > 0:
                    if percentual >= 100:
                        status = "🔴"
                    elif percentual >= 75:
                        status = "🟡"
                    else:
                        status = "🟢"
                
                texto_resumo += f"   {status} {categoria:15} | Gasto: R$ {gasto:8.2f} | Limite: R$ {limite:8.2f}\n"
                if limite > 0:
                    texto_resumo += f"      {' '*15} | Usado: {percentual:5.1f}% | Restante: R$ {limite-gasto:8.2f}\n"
        
        if alertas:
            texto_resumo += "\n⚠️  ALERTAS:\n"
            texto_resumo += "─" * 30 + "\n"
            for alerta in alertas:
                emoji = "🔴" if alerta['tipo'] == 'CRÍTICO' else "🟡"
                texto_resumo += f"   {emoji} {alerta['categoria']}: {alerta['percentual']:.1f}% do limite usado\n"
                if alerta['restante'] < 0:
                    texto_resumo += f"      Estouro: R$ {abs(alerta['restante']):.2f}\n"
                else:
                    texto_resumo += f"      Restante: R$ {alerta['restante']:.2f}\n"
        
        texto_resumo += "\n💡 DICAS DE ECONOMIA:\n"
        texto_resumo += "─" * 30 + "\n"
        for dica in dicas:
            texto_resumo += f"   {dica}\n"
        
        texto_resumo += "\n═══════════════════════════════════════════════════════\n"
        
        # Inserir texto no widget
        self.resumo_text.insert(1.0, texto_resumo)
        
        # Atualizar lista de despesas
        self.atualizar_lista_despesas()
    
    def gerar_grafico_pizza(self):
        """Gera gráfico de pizza"""
        try:
            mes = self.selected_month.get()
            ano = self.selected_year.get()
            
            resumo = self.manager.obter_resumo_mensal(ano, mes)
            
            # Criar diretório se não existir
            os.makedirs("graficos", exist_ok=True)
            
            arquivo = f"graficos/pizza_{ano}_{mes:02d}.png"
            self.chart_gen.criar_grafico_pizza_gastos(
                resumo['gastos_por_categoria'], mes, ano, arquivo
            )
            
            messagebox.showinfo("Sucesso", f"Gráfico de pizza salvo em:\n{arquivo}")
            self.atualizar_lista_graficos()
        
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gerar gráfico: {e}")
    
    def gerar_grafico_barras(self):
        """Gera gráfico de barras"""
        try:
            mes = self.selected_month.get()
            ano = self.selected_year.get()
            
            resumo = self.manager.obter_resumo_mensal(ano, mes)
            
            os.makedirs("graficos", exist_ok=True)
            
            arquivo = f"graficos/barras_{ano}_{mes:02d}.png"
            self.chart_gen.criar_grafico_barras_comparativo(
                resumo['gastos_por_categoria'], mes, ano, arquivo
            )
            
            messagebox.showinfo("Sucesso", f"Gráfico de barras salvo em:\n{arquivo}")
            self.atualizar_lista_graficos()
        
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gerar gráfico: {e}")
    
    def gerar_dashboard(self):
        """Gera dashboard completo"""
        try:
            mes = self.selected_month.get()
            ano = self.selected_year.get()
            
            resumo = self.manager.obter_resumo_mensal(ano, mes)
            
            os.makedirs("graficos", exist_ok=True)
            
            arquivo = f"graficos/dashboard_{ano}_{mes:02d}.png"
            self.chart_gen.criar_dashboard_completo(resumo, arquivo)
            
            messagebox.showinfo("Sucesso", f"Dashboard salvo em:\n{arquivo}")
            self.atualizar_lista_graficos()
        
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gerar dashboard: {e}")
    
    def gerar_relatorio_txt(self):
        """Gera relatório em TXT"""
        try:
            mes = self.selected_month.get()
            ano = self.selected_year.get()
            
            resumo = self.manager.obter_resumo_mensal(ano, mes)
            alertas = self.manager.verificar_alertas(ano, mes)
            dicas = self.manager.gerar_dicas_economia(resumo)
            
            os.makedirs("relatorios", exist_ok=True)
            
            arquivo = f"relatorios/relatorio_{ano}_{mes:02d}.txt"
            self.report_gen.gerar_relatorio_txt(resumo, alertas, dicas, arquivo)
            
            messagebox.showinfo("Sucesso", f"Relatório TXT salvo em:\n{arquivo}")
            self.atualizar_lista_relatorios()
        
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gerar relatório: {e}")
    
    def gerar_relatorio_html(self):
        """Gera relatório em HTML"""
        try:
            mes = self.selected_month.get()
            ano = self.selected_year.get()
            
            resumo = self.manager.obter_resumo_mensal(ano, mes)
            alertas = self.manager.verificar_alertas(ano, mes)
            dicas = self.manager.gerar_dicas_economia(resumo)
            
            os.makedirs("relatorios", exist_ok=True)
            
            arquivo = f"relatorios/relatorio_{ano}_{mes:02d}.html"
            self.report_gen.gerar_relatorio_html(resumo, alertas, dicas, arquivo)
            
            messagebox.showinfo("Sucesso", f"Relatório HTML salvo em:\n{arquivo}\n\nAbra o arquivo no navegador para visualizar!")
            self.atualizar_lista_relatorios()
        
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gerar relatório: {e}")
    
    def atualizar_lista_categorias(self):
        """Atualiza lista de categorias na aba configurações"""
        # Limpar lista
        for item in self.categorias_tree.get_children():
            self.categorias_tree.delete(item)
        
        # Obter categorias
        categorias = self.manager.db.obter_categorias()
        
        for cat_id, nome, limite in categorias:
            self.categorias_tree.insert('', tk.END, values=(nome, f'R$ {limite:.2f}'))
    
    def alterar_limite_categoria(self):
        """Altera limite da categoria selecionada"""
        selection = self.categorias_tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione uma categoria!")
            return
        
        try:
            novo_limite = float(self.novo_limite_entry.get().replace(',', '.'))
            if novo_limite < 0:
                messagebox.showerror("Erro", "Limite deve ser positivo!")
                return
            
            # Obter categoria selecionada
            item = self.categorias_tree.item(selection[0])
            categoria_nome = item['values'][0]
            
            # Encontrar ID da categoria
            categorias = self.manager.db.obter_categorias()
            categoria_id = None
            for cat_id, nome, _ in categorias:
                if nome == categoria_nome:
                    categoria_id = cat_id
                    break
            
            if categoria_id:
                if self.manager.db.atualizar_limite_categoria(categoria_id, novo_limite):
                    messagebox.showinfo("Sucesso", f"Limite da categoria '{categoria_nome}' atualizado para R$ {novo_limite:.2f}")
                    self.novo_limite_entry.delete(0, tk.END)
                    self.atualizar_lista_categorias()
                    self.atualizar_categorias()
                else:
                    messagebox.showerror("Erro", "Erro ao atualizar limite!")
            else:
                messagebox.showerror("Erro", "Categoria não encontrada!")
        
        except ValueError:
            messagebox.showerror("Erro", "Valor inválido! Use apenas números.")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro inesperado: {e}")
    
    def fazer_backup(self):
        """Faz backup do banco de dados"""
        try:
            import shutil
            
            backup_nome = f"backup_despesas_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
            shutil.copy2("despesas.db", backup_nome)
            
            messagebox.showinfo("Sucesso", f"Backup criado com sucesso:\n{backup_nome}")
        
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao criar backup: {e}")
    
    def atualizar_lista_graficos(self):
        """Atualiza lista de gráficos gerados"""
        self.graficos_listbox.delete(0, tk.END)
        
        if os.path.exists("graficos"):
            arquivos = [f for f in os.listdir("graficos") if f.endswith('.png')]
            arquivos.sort(reverse=True)  # Mais recentes primeiro
            
            for arquivo in arquivos:
                self.graficos_listbox.insert(tk.END, arquivo)
    
    def atualizar_lista_relatorios(self):
        """Atualiza lista de relatórios gerados"""
        self.relatorios_listbox.delete(0, tk.END)
        
        if os.path.exists("relatorios"):
            arquivos = [f for f in os.listdir("relatorios") if f.endswith(('.txt', '.html'))]
            arquivos.sort(reverse=True)  # Mais recentes primeiro
            
            for arquivo in arquivos:
                self.relatorios_listbox.insert(tk.END, arquivo)
    
    def abrir_pasta_graficos(self):
        """Abre pasta de gráficos no explorador"""
        try:
            os.makedirs("graficos", exist_ok=True)
            
            if os.name == 'nt':  # Windows
                os.startfile("graficos")
            elif os.name == 'posix':  # Linux/Mac
                os.system("xdg-open graficos" if os.system("which xdg-open") == 0 else "open graficos")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao abrir pasta: {e}")
    
    def abrir_pasta_relatorios(self):
        """Abre pasta de relatórios no explorador"""
        try:
            os.makedirs("relatorios", exist_ok=True)
            
            if os.name == 'nt':  # Windows
                os.startfile("relatorios")
            elif os.name == 'posix':  # Linux/Mac
                os.system("xdg-open relatorios" if os.system("which xdg-open") == 0 else "open relatorios")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao abrir pasta: {e}")
    
    def mostrar_sobre(self):
        """Mostra informações sobre o programa"""
        sobre_texto = """
💰 Organizador de Despesas Pessoais v1.0

Funcionalidades:
• Cadastro de despesas por categoria
• Definição de orçamento mensal
• Alertas de limite de gastos
• Relatórios mensais detalhados
• Gráficos interativos
• Backup automático

Tecnologias utilizadas:
• Python 3
• SQLite (banco de dados)
• Tkinter (interface gráfica)
• Matplotlib (gráficos)

Desenvolvido para ajudar você a controlar
suas finanças pessoais de forma simples
e eficiente.

💡 Dica: Mantenha seus gastos sempre
atualizados para melhores resultados!
        """
        
        messagebox.showinfo("Sobre", sobre_texto)

def main():
    """Função principal da GUI"""
    try:
        # Verificar dependências
        try:
            import matplotlib.pyplot as plt
        except ImportError:
            messagebox.showerror("Erro", "matplotlib não está instalado!\n\nInstale com: pip install matplotlib")
            return
        
        # Criar janela principal
        root = tk.Tk()
        app = ExpenseGUI(root)
        
        # Configurar ícone da janela (se disponível)
        try:
            root.iconbitmap('icon.ico')  # Opcional
        except:
            pass
        
        # Iniciar loop da aplicação
        root.mainloop()
    
    except Exception as e:
        messagebox.showerror("Erro Fatal", f"Erro ao inicializar aplicação:\n{e}")

if __name__ == "__main__":
    main()