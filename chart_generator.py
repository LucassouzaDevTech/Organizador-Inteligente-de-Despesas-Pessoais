import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta
import numpy as np
from typing import List, Dict, Tuple

# Configurar matplotlib para usar fontes que suportam caracteres especiais
plt.rcParams['font.family'] = 'DejaVu Sans'

class ChartGenerator:
    def __init__(self):
        # Configuração de cores
        self.cores_categorias = [
            '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', 
            '#FFEAA7', '#DDA0DD', '#98D8C8', '#F7DC6F'
        ]
    
    def criar_grafico_pizza_gastos(self, gastos_categoria: List[Tuple], mes: int, ano: int, salvar_arquivo: str = None):
        """Cria gráfico de pizza dos gastos por categoria"""
        categorias = []
        valores = []
        cores = []
        
        for i, (categoria, limite, gasto) in enumerate(gastos_categoria):
            if gasto > 0:  # Só incluir categorias com gastos
                categorias.append(categoria)
                valores.append(gasto)
                cores.append(self.cores_categorias[i % len(self.cores_categorias)])
        
        if not valores:
            print("Nenhum gasto encontrado para criar o gráfico!")
            return
        
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Criar gráfico de pizza
        wedges, texts, autotexts = ax.pie(valores, labels=categorias, colors=cores,
                                         autopct='%1.1f%%', startangle=90,
                                         textprops={'fontsize': 10})
        
        # Melhorar aparência
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        ax.set_title(f'Distribuição de Gastos - {mes:02d}/{ano}', 
                    fontsize=16, fontweight='bold', pad=20)
        
        # Adicionar legenda com valores
        legenda_labels = [f'{cat}: R$ {val:.2f}' for cat, val in zip(categorias, valores)]
        ax.legend(wedges, legenda_labels, title="Categorias", loc="center left", 
                 bbox_to_anchor=(1, 0, 0.5, 1))
        
        plt.tight_layout()
        
        if salvar_arquivo:
            plt.savefig(salvar_arquivo, dpi=300, bbox_inches='tight')
            print(f"Gráfico salvo como: {salvar_arquivo}")
        else:
            plt.show()
    
    def criar_grafico_barras_comparativo(self, gastos_categoria: List[Tuple], mes: int, ano: int, salvar_arquivo: str = None):
        """Cria gráfico de barras comparando gastos vs limites"""
        categorias = []
        gastos = []
        limites = []
        
        for categoria, limite, gasto in gastos_categoria:
            if limite > 0 or gasto > 0:  # Incluir se há limite ou gasto
                categorias.append(categoria.replace(' ', '\n'))  # Quebrar nomes longos
                gastos.append(gasto)
                limites.append(limite)
        
        if not categorias:
            print("Nenhum dado encontrado para criar o gráfico!")
            return
        
        fig, ax = plt.subplots(figsize=(12, 8))
        
        x = np.arange(len(categorias))
        largura = 0.35
        
        # Criar barras
        barras_gastos = ax.bar(x - largura/2, gastos, largura, label='Gastos Reais',
                              color='#FF6B6B', alpha=0.8)
        barras_limites = ax.bar(x + largura/2, limites, largura, label='Limites',
                               color='#4ECDC4', alpha=0.8)
        
        # Configurar gráfico
        ax.set_xlabel('Categorias', fontsize=12, fontweight='bold')
        ax.set_ylabel('Valor (R$)', fontsize=12, fontweight='bold')
        ax.set_title(f'Gastos vs Limites por Categoria - {mes:02d}/{ano}', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.set_xticks(x)
        ax.set_xticklabels(categorias, rotation=45, ha='right')
        ax.legend()
        
        # Adicionar valores nas barras
        for barra in barras_gastos:
            altura = barra.get_height()
            if altura > 0:
                ax.annotate(f'R$ {altura:.0f}',
                           xy=(barra.get_x() + barra.get_width() / 2, altura),
                           xytext=(0, 3), textcoords="offset points",
                           ha='center', va='bottom', fontsize=9)
        
        # Adicionar linha indicando 100% do limite
        for i, (gasto, limite) in enumerate(zip(gastos, limites)):
            if limite > 0 and gasto > limite:
                ax.plot([i-0.4, i+0.4], [limite, limite], 'r--', linewidth=2, alpha=0.7)
        
        plt.tight_layout()
        
        if salvar_arquivo:
            plt.savefig(salvar_arquivo, dpi=300, bbox_inches='tight')
            print(f"Gráfico salvo como: {salvar_arquivo}")
        else:
            plt.show()
    
    def criar_grafico_evolucao_mensal(self, categoria_stats: Dict, salvar_arquivo: str = None):
        """Cria gráfico de linha mostrando evolução dos gastos"""
        if not categoria_stats or not categoria_stats['gastos_mensais']:
            print("Dados insuficientes para criar gráfico de evolução!")
            return
        
        dados = categoria_stats['gastos_mensais']
        dados.reverse()  # Ordenar do mais antigo para o mais recente
        
        datas = [f"{d['mes']:02d}/{d['ano']}" for d in dados]
        gastos = [d['gasto'] for d in dados]
        limites = [d['limite'] for d in dados]
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Linha dos gastos
        ax.plot(datas, gastos, marker='o', linewidth=2, markersize=6,
               color='#FF6B6B', label='Gastos Reais')
        
        # Linha dos limites (se houver)
        if any(l > 0 for l in limites):
            ax.plot(datas, limites, marker='s', linewidth=2, markersize=4,
                   color='#4ECDC4', linestyle='--', label='Limites')
        
        # Adicionar valores nos pontos
        for i, (data, gasto) in enumerate(zip(datas, gastos)):
            if gasto > 0:
                ax.annotate(f'R$ {gasto:.0f}', (i, gasto), 
                           textcoords="offset points", xytext=(0,10), ha='center')
        
        ax.set_title(f'Evolução de Gastos - {categoria_stats["categoria"]}', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.set_xlabel('Mês/Ano', fontsize=12)
        ax.set_ylabel('Valor (R$)', fontsize=12)
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        # Rotacionar labels do eixo x se necessário
        if len(datas) > 6:
            plt.xticks(rotation=45)
        
        plt.tight_layout()
        
        if salvar_arquivo:
            plt.savefig(salvar_arquivo, dpi=300, bbox_inches='tight')
            print(f"Gráfico salvo como: {salvar_arquivo}")
        else:
            plt.show()
    
    def criar_dashboard_completo(self, resumo: Dict, salvar_arquivo: str = None):
        """Cria um dashboard com múltiplos gráficos"""
        fig = plt.figure(figsize=(16, 10))
        
        # Configurar subplot
        gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)
        
        # 1. Gráfico de pizza (superior esquerdo)
        ax1 = fig.add_subplot(gs[0, 0])
        categorias = []
        valores = []
        cores = []
        
        for i, (categoria, limite, gasto) in enumerate(resumo['gastos_por_categoria']):
            if gasto > 0:
                categorias.append(categoria)
                valores.append(gasto)
                cores.append(self.cores_categorias[i % len(self.cores_categorias)])
        
        if valores:
            ax1.pie(valores, labels=categorias, colors=cores, autopct='%1.1f%%', startangle=90)
            ax1.set_title('Distribuição por Categoria')
        
        # 2. Gráfico de barras (superior direito)
        ax2 = fig.add_subplot(gs[0, 1])
        cat_names = [cat[:10] for cat, _, _ in resumo['gastos_por_categoria'] if _ > 0 or gasto > 0]
        gastos_vals = [gasto for _, _, gasto in resumo['gastos_por_categoria'] if _ > 0 or gasto > 0]
        limites_vals = [limite for _, limite, _ in resumo['gastos_por_categoria'] if limite > 0 or _ > 0]
        
        if cat_names:
            x_pos = range(len(cat_names))
            ax2.bar(x_pos, gastos_vals, alpha=0.7, color='#FF6B6B', label='Gastos')
            ax2.bar(x_pos, limites_vals, alpha=0.3, color='#4ECDC4', label='Limites')
            ax2.set_xticks(x_pos)
            ax2.set_xticklabels(cat_names, rotation=45)
            ax2.set_title('Gastos vs Limites')
            ax2.legend()
        
        # 3. Resumo textual (inferior)
        ax3 = fig.add_subplot(gs[1, :])
        ax3.axis('off')
        
        resumo_texto = f"""
        RESUMO MENSAL - {resumo['mes']:02d}/{resumo['ano']}
        
        💰 Total Gasto: R$ {resumo['total_gasto']:.2f}
        🎯 Orçamento Total: R$ {resumo['total_limite']:.2f}
        📊 Percentual Usado: {resumo['percentual_usado']:.1f}%
        
        STATUS: {'✅ Dentro do orçamento' if resumo['percentual_usado'] <= 100 else '⚠️ Acima do orçamento'}
        """
        
        ax3.text(0.1, 0.5, resumo_texto, transform=ax3.transAxes, fontsize=12,
                verticalalignment='center', bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgray"))
        
        fig.suptitle(f'Dashboard Financeiro - {resumo["mes"]:02d}/{resumo["ano"]}', 
                    fontsize=16, fontweight='bold')
        
        if salvar_arquivo:
            plt.savefig(salvar_arquivo, dpi=300, bbox_inches='tight')
            print(f"Dashboard salvo como: {salvar_arquivo}")
        else:
            plt.show()
            # chart_generator.py

import matplotlib.pyplot as plt

class ChartGenerator:
    def __init__(self, dados_por_categoria):
        self.dados = dados_por_categoria

    def gerar_pizza(self):
        if not self.dados:
            print("❗ Nenhum dado para gerar o gráfico.")
            return

        categorias = list(self.dados.keys())
        valores = list(self.dados.values())

        plt.figure(figsize=(6, 6))
        plt.pie(valores, labels=categorias, autopct='%1.1f%%', startangle=140)
        plt.title('Distribuição de Despesas por Categoria')
        plt.axis('equal')
        plt.show()
