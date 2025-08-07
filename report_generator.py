from datetime import datetime
from typing import Dict, List
import os

class ReportGenerator:
    def __init__(self):
        self.meses_nomes = [
            'Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho',
            'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro'
        ]
    
    def gerar_relatorio_console(self, resumo: Dict, alertas: List[Dict], dicas: List[str]):
        """Gera relatório formatado para exibição no console"""
        mes_nome = self.meses_nomes[resumo['mes'] - 1]
        
        print("=" * 60)
        print(f"📊 RELATÓRIO MENSAL - {mes_nome.upper()} {resumo['ano']}")
        print("=" * 60)
        
        # Resumo geral
        print(f"\n💰 RESUMO GERAL:")
        print(f"   Total Gasto: R$ {resumo['total_gasto']:.2f}")
        print(f"   Orçamento Total: R$ {resumo['total_limite']:.2f}")
        print(f"   Percentual Usado: {resumo['percentual_usado']:.1f}%")
        
        if resumo['total_limite'] > 0:
            sobra = resumo['total_limite'] - resumo['total_gasto']
            if sobra > 0:
                print(f"   💚 Sobra do orçamento: R$ {sobra:.2f}")
            else:
                print(f"   🔴 Estouro do orçamento: R$ {abs(sobra):.2f}")
        
        # Gastos por categoria
        print(f"\n📋 GASTOS POR CATEGORIA:")
        print("-" * 50)
        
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
                
                print(f"   {status} {categoria:15} | Gasto: R$ {gasto:8.2f} | Limite: R$ {limite:8.2f}")
                if limite > 0:
                    print(f"      {' '*15} | Usado: {percentual:5.1f}% | Restante: R$ {limite-gasto:8.2f}")
        
        # Alertas
        if alertas:
            print(f"\n⚠️  ALERTAS:")
            print("-" * 30)
            for alerta in alertas:
                emoji = "🔴" if alerta['tipo'] == 'CRÍTICO' else "🟡"
                print(f"   {emoji} {alerta['categoria']}: {alerta['percentual']:.1f}% do limite usado")
                if alerta['restante'] < 0:
                    print(f"      Estouro: R$ {abs(alerta['restante']):.2f}")
                else:
                    print(f"      Restante: R$ {alerta['restante']:.2f}")
        
        # Dicas
        print(f"\n💡 DICAS DE ECONOMIA:")
        print("-" * 30)
        for dica in dicas:
            print(f"   {dica}")
        
        # Despesas do mês
        if resumo['despesas']:
            print(f"\n📝 ÚLTIMAS DESPESAS:")
            print("-" * 50)
            for i, (despesa_id, descricao, valor, categoria, data) in enumerate(resumo['despesas'][:10]):
                data_formatada = datetime.strptime(data, '%Y-%m-%d').strftime('%d/%m')
                print(f"   {data_formatada} | {categoria:12} | R$ {valor:7.2f} | {descricao[:25]}")
            
            if len(resumo['despesas']) > 10:
                print(f"   ... e mais {len(resumo['despesas']) - 10} despesas")
        
        print("=" * 60)
    
    def gerar_relatorio_txt(self, resumo: Dict, alertas: List[Dict], dicas: List[str], nome_arquivo: str = None) -> str:
        """Gera relatório em arquivo TXT"""
        if nome_arquivo is None:
            nome_arquivo = f"relatorio_{resumo['ano']}_{resumo['mes']:02d}.txt"
        
        mes_nome = self.meses_nomes[resumo['mes'] - 1]
        
        with open(nome_arquivo, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write(f"📊 RELATÓRIO MENSAL - {mes_nome.upper()} {resumo['ano']}\n")
            f.write("=" * 60 + "\n")
            f.write(f"Gerado em: {datetime.now().strftime('%d/%m/%Y às %H:%M')}\n\n")
            
            # Resumo geral
            f.write("💰 RESUMO GERAL:\n")
            f.write(f"   Total Gasto: R$ {resumo['total_gasto']:.2f}\n")
            f.write(f"   Orçamento Total: R$ {resumo['total_limite']:.2f}\n")
            f.write(f"   Percentual Usado: {resumo['percentual_usado']:.1f}%\n")
            
            if resumo['total_limite'] > 0:
                sobra = resumo['total_limite'] - resumo['total_gasto']
                if sobra > 0:
                    f.write(f"   💚 Sobra do orçamento: R$ {sobra:.2f}\n")
                else:
                    f.write(f"   🔴 Estouro do orçamento: R$ {abs(sobra):.2f}\n")
            
            # Gastos por categoria
            f.write("\n📋 GASTOS POR CATEGORIA:\n")
            f.write("-" * 50 + "\n")
            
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
                    
                    f.write(f"   {status} {categoria:15} | Gasto: R$ {gasto:8.2f} | Limite: R$ {limite:8.2f}\n")
                    if limite > 0:
                        f.write(f"      {' '*15} | Usado: {percentual:5.1f}% | Restante: R$ {limite-gasto:8.2f}\n")
            
            # Alertas
            if alertas:
                f.write("\n⚠️  ALERTAS:\n")
                f.write("-" * 30 + "\n")
                for alerta in alertas:
                    emoji = "🔴" if alerta['tipo'] == 'CRÍTICO' else "🟡"
                    f.write(f"   {emoji} {alerta['categoria']}: {alerta['percentual']:.1f}% do limite usado\n")
                    if alerta['restante'] < 0:
                        f.write(f"      Estouro: R$ {abs(alerta['restante']):.2f}\n")
                    else:
                        f.write(f"      Restante: R$ {alerta['restante']:.2f}\n")
            
            # Dicas
            f.write("\n💡 DICAS DE ECONOMIA:\n")
            f.write("-" * 30 + "\n")
            for dica in dicas:
                f.write(f"   {dica}\n")
            
            # Despesas detalhadas
            f.write("\n📝 DESPESAS DETALHADAS:\n")
            f.write("-" * 60 + "\n")
            f.write(f"{'Data':<10} | {'Categoria':<12} | {'Valor':<10} | Descrição\n")
            f.write("-" * 60 + "\n")
            
            for despesa_id, descricao, valor, categoria, data in resumo['despesas']:
                data_formatada = datetime.strptime(data, '%Y-%m-%d').strftime('%d/%m/%Y')
                f.write(f"{data_formatada:<10} | {categoria:<12} | R$ {valor:>7.2f} | {descricao}\n")
            
            f.write("\n" + "=" * 60 + "\n")
            f.write(f"Total de despesas: {len(resumo['despesas'])}\n")
            f.write("=" * 60 + "\n")
        
        return nome_arquivo
    
    def gerar_relatorio_html(self, resumo: Dict, alertas: List[Dict], dicas: List[str], nome_arquivo: str = None) -> str:
        """Gera relatório em HTML com formatação"""
        if nome_arquivo is None:
            nome_arquivo = f"relatorio_{resumo['ano']}_{resumo['mes']:02d}.html"
        
        mes_nome = self.meses_nomes[resumo['mes'] - 1]
        
        html_content = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Relatório Financeiro - {mes_nome} {resumo['ano']}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 1000px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            background: white;
            border-radius: 10px;
            padding: 30px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #2c3e50;
            text-align: center;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        .resumo {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
        }}
        .categoria {{
            display: flex;
            justify-content: space-between;
            padding: 10px;
            margin: 5px 0;
            background: #f8f9fa;
            border-radius: 5px;
            border-left: 4px solid #3498db;
        }}
        .categoria.critico {{
            border-left-color: #e74c3c;
            background: #fdf2f2;
        }}
        .categoria.atencao {{
            border-left-color: #f39c12;
            background: #fef9e7;
        }}
        .categoria.ok {{
            border-left-color: #27ae60;
            background: #f2f9f5;
        }}
        .alertas {{
            background: #fff3cd;
            border: 1px solid #ffeaa7;
            padding: 15px;
            border-radius: 5px;
            margin: 15px 0;
        }}
        .dicas {{
            background: #e8f5e8;
            border: 1px solid #c3e6cb;
            padding: 15px;
            border-radius: 5px;
            margin: 15px 0;
        }}
        .despesas-table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}
        .despesas-table th, .despesas-table td {{
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
        }}
        .despesas-table th {{
            background-color: #3498db;
            color: white;
        }}
        .despesas-table tr:nth-child(even) {{
            background-color: #f2f2f2;
        }}
        .progress-bar {{
            width: 100%;
            height: 20px;
            background-color: #ecf0f1;
            border-radius: 10px;
            overflow: hidden;
            margin: 5px 0;
        }}
        .progress-fill {{
            height: 100%;
            background: linear-gradient(90deg, #27ae60, #f39c12, #e74c3c);
            transition: width 0.3s ease;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 Relatório Financeiro - {mes_nome} {resumo['ano']}</h1>
        <p style="text-align: center; color: #7f8c8d;">Gerado em {datetime.now().strftime('%d/%m/%Y às %H:%M')}</p>
        
        <div class="resumo">
            <h2>💰 Resumo Geral</h2>
            <p><strong>Total Gasto:</strong> R$ {resumo['total_gasto']:.2f}</p>
            <p><strong>Orçamento Total:</strong> R$ {resumo['total_limite']:.2f}</p>
            <p><strong>Percentual Usado:</strong> {resumo['percentual_usado']:.1f}%</p>
            <div class="progress-bar">
                <div class="progress-fill" style="width: {min(resumo['percentual_usado'], 100):.1f}%"></div>
            </div>
        </div>
        
        <h2>📋 Gastos por Categoria</h2>
"""
        
        # Categorias
        for categoria, limite, gasto in resumo['gastos_por_categoria']:
            if gasto > 0 or limite > 0:
                percentual = (gasto / limite * 100) if limite > 0 else 0
                
                if limite > 0:
                    if percentual >= 100:
                        classe = "critico"
                        status = "🔴"
                    elif percentual >= 75:
                        classe = "atencao"
                        status = "🟡"
                    else:
                        classe = "ok"
                        status = "🟢"
                else:
                    classe = ""
                    status = ""
                
                html_content += f"""
        <div class="categoria {classe}">
            <div>
                <strong>{status} {categoria}</strong><br>
                <small>Usado: {percentual:.1f}% | Restante: R$ {limite-gasto:.2f}</small>
            </div>
            <div style="text-align: right">
                <strong>R$ {gasto:.2f}</strong><br>
                <small>de R$ {limite:.2f}</small>
            </div>
        </div>
"""
        
        # Alertas
        if alertas:
            html_content += """
        <div class="alertas">
            <h3>⚠️ Alertas</h3>
"""
            for alerta in alertas:
                emoji = "🔴" if alerta['tipo'] == 'CRÍTICO' else "🟡"
                html_content += f"            <p>{emoji} <strong>{alerta['categoria']}</strong>: {alerta['percentual']:.1f}% do limite usado</p>\n"
            html_content += "        </div>\n"
        
        # Dicas
        html_content += """
        <div class="dicas">
            <h3>💡 Dicas de Economia</h3>
"""
        for dica in dicas:
            html_content += f"            <p>{dica}</p>\n"
        html_content += "        </div>\n"
        
        # Tabela de despesas
        html_content += """
        <h2>📝 Despesas Detalhadas</h2>
        <table class="despesas-table">
            <thead>
                <tr>
                    <th>Data</th>
                    <th>Categoria</th>
                    <th>Valor</th>
                    <th>Descrição</th>
                </tr>
            </thead>
            <tbody>
"""
        
        for despesa_id, descricao, valor, categoria, data in resumo['despesas']:
            data_formatada = datetime.strptime(data, '%Y-%m-%d').strftime('%d/%m/%Y')
            html_content += f"""
                <tr>
                    <td>{data_formatada}</td>
                    <td>{categoria}</td>
                    <td>R$ {valor:.2f}</td>
                    <td>{descricao}</td>
                </tr>
"""
        
        html_content += f"""
            </tbody>
        </table>
        
        <p style="text-align: center; margin-top: 30px; color: #7f8c8d;">
            <strong>Total de despesas:</strong> {len(resumo['despesas'])} | 
            <strong>Última atualização:</strong> {datetime.now().strftime('%d/%m/%Y às %H:%M')}
        </p>
    </div>
</body>
</html>
"""
        
        with open(nome_arquivo, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return nome_arquivo
    
    def gerar_resumo_rapido(self, resumo: Dict) -> str:
        """Gera resumo rápido em uma linha"""
        mes_nome = self.meses_nomes[resumo['mes'] - 1]
        status = "🟢 OK" if resumo['percentual_usado'] <= 100 else "🔴 ATENÇÃO"
        
        return f"{status} | {mes_nome}/{resumo['ano']} | Gasto: R$ {resumo['total_gasto']:.2f} ({resumo['percentual_usado']:.1f}%)"