from datetime import datetime
from typing import List, Dict, Tuple
from database import DatabaseManager

class ExpenseManager:
    def __init__(self):
        self.db = DatabaseManager()
    
    def adicionar_despesa(self, descricao: str, valor: float, categoria_nome: str, data: str = None) -> bool:
        """Adiciona uma despesa pelo nome da categoria"""
        categorias = self.db.obter_categorias()
        categoria_id = None
        
        for cat_id, nome, _ in categorias:
            if nome.lower() == categoria_nome.lower():
                categoria_id = cat_id
                break
        
        if categoria_id is None:
            print(f"Categoria '{categoria_nome}' não encontrada!")
            return False
        
        return self.db.adicionar_despesa(descricao, valor, categoria_id, data)
    
    def obter_resumo_mensal(self, ano: int = None, mes: int = None) -> Dict:
        """Retorna resumo das despesas do mês"""
        if ano is None:
            ano = datetime.now().year
        if mes is None:
            mes = datetime.now().month
        
        gastos_categoria = self.db.obter_gastos_categoria_mes(ano, mes)
        despesas = self.db.obter_despesas_mes(ano, mes)
        
        total_gasto = sum(gasto for _, _, gasto in gastos_categoria)
        total_limite = sum(limite for _, limite, _ in gastos_categoria)
        
        return {
            'ano': ano,
            'mes': mes,
            'total_gasto': total_gasto,
            'total_limite': total_limite,
            'gastos_por_categoria': gastos_categoria,
            'despesas': despesas,
            'percentual_usado': (total_gasto / total_limite * 100) if total_limite > 0 else 0
        }
    
    def verificar_alertas(self, ano: int = None, mes: int = None) -> List[Dict]:
        """Verifica categorias próximas do limite"""
        if ano is None:
            ano = datetime.now().year
        if mes is None:
            mes = datetime.now().month
        
        gastos_categoria = self.db.obter_gastos_categoria_mes(ano, mes)
        alertas = []
        
        for categoria, limite, gasto in gastos_categoria:
            if limite > 0:
                percentual = (gasto / limite) * 100
                
                if percentual >= 90:
                    alertas.append({
                        'categoria': categoria,
                        'tipo': 'CRÍTICO',
                        'percentual': percentual,
                        'gasto': gasto,
                        'limite': limite,
                        'restante': limite - gasto
                    })
                elif percentual >= 75:
                    alertas.append({
                        'categoria': categoria,
                        'tipo': 'ATENÇÃO',
                        'percentual': percentual,
                        'gasto': gasto,
                        'limite': limite,
                        'restante': limite - gasto
                    })
        
        return alertas
    
    def gerar_dicas_economia(self, resumo: Dict) -> List[str]:
        """Gera dicas de economia baseadas nos gastos"""
        dicas = []
        
        for categoria, limite, gasto in resumo['gastos_por_categoria']:
            if limite > 0:
                percentual = (gasto / limite) * 100
                
                if percentual > 100:
                    dicas.append(f"⚠️ Você estourou o orçamento de {categoria} em {percentual-100:.1f}%!")
                elif percentual > 80:
                    if 'Alimentação' in categoria:
                        dicas.append("🍽️ Considere cozinhar mais em casa para economizar em alimentação")
                    elif 'Transporte' in categoria:
                        dicas.append("🚲 Que tal usar transporte público ou bicicleta algumas vezes?")
                    elif 'Entretenimento' in categoria:
                        dicas.append("🎬 Procure por atividades gratuitas como parques e eventos culturais")
        
        if resumo['percentual_usado'] < 70:
            dicas.append("👏 Parabéns! Você está controlando bem seus gastos este mês!")
        
        if not dicas:
            dicas.append("💡 Continue acompanhando seus gastos para manter o controle financeiro!")
        
        return dicas
    
    def obter_estatisticas_categoria(self, categoria_nome: str, meses: int = 6) -> Dict:
        """Retorna estatísticas de uma categoria nos últimos meses"""
        hoje = datetime.now()
        gastos_mensais = []
        
        for i in range(meses):
            mes_atual = hoje.month - i
            ano_atual = hoje.year
            
            if mes_atual <= 0:
                mes_atual += 12
                ano_atual -= 1
            
            gastos = self.db.obter_gastos_categoria_mes(ano_atual, mes_atual)
            
            for categoria, limite, gasto in gastos:
                if categoria.lower() == categoria_nome.lower():
                    gastos_mensais.append({
                        'mes': mes_atual,
                        'ano': ano_atual,
                        'gasto': gasto,
                        'limite': limite
                    })
                    break
        
        if gastos_mensais:
            gastos = [g['gasto'] for g in gastos_mensais]
            return {
                'categoria': categoria_nome,
                'gastos_mensais': gastos_mensais,
                'media': sum(gastos) / len(gastos),
                'maior_gasto': max(gastos),
                'menor_gasto': min(gastos)
            }
        # expense_manager.py

class ExpenseManager:
    def __init__(self):
        self.despesas = []

    def adicionar_despesa(self, valor, categoria, data=None):
        self.despesas.append({
            'valor': valor,
            'categoria': categoria,
            'data': data
        })

    def listar_despesas(self):
        return self.despesas

    def total_por_categoria(self):
        totais = {}
        for despesa in self.despesas:
            cat = despesa['categoria']
            totais[cat] = totais.get(cat, 0) + despesa['valor']
        return totais

    def total_geral(self):
        return sum([d['valor'] for d in self.despesas])

        return None
    # expense_manager.py

class ExpenseManager:
    def __init__(self):
        self.despesas = []

    def adicionar_despesa(self, valor, categoria, data=None):
        self.despesas.append({
            'valor': valor,
            'categoria': categoria,
            'data': data
        })

    def listar_despesas(self):
        return self.despesas

    def total_por_categoria(self):
        totais = {}
        for despesa in self.despesas:
            cat = despesa['categoria']
            totais[cat] = totais.get(cat, 0) + despesa['valor']
        return totais

    def total_geral(self):
        return sum([d['valor'] for d in self.despesas])
