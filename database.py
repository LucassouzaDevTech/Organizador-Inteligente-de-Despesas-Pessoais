import sqlite3
from datetime import datetime
from typing import List, Tuple, Optional

class DatabaseManager:
    def __init__(self, db_path: str = "despesas.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Inicializa o banco de dados e cria as tabelas necessárias"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Tabela de categorias
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS categorias (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL UNIQUE,
                    limite_mensal REAL DEFAULT 0
                )
            ''')
            
            # Tabela de despesas
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS despesas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    descricao TEXT NOT NULL,
                    valor REAL NOT NULL,
                    categoria_id INTEGER NOT NULL,
                    data TEXT NOT NULL,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (categoria_id) REFERENCES categorias (id)
                )
            ''')
            
            # Inserir categorias padrão
            categorias_default = [
                ('Alimentação', 500.00),
                ('Transporte', 200.00),
                ('Estudos', 150.00),
                ('Entretenimento', 100.00),
                ('Saúde', 200.00),
                ('Outros', 100.00)
            ]
            
            for nome, limite in categorias_default:
                cursor.execute('''
                    INSERT OR IGNORE INTO categorias (nome, limite_mensal) 
                    VALUES (?, ?)
                ''', (nome, limite))
            
            conn.commit()
    
    def adicionar_despesa(self, descricao: str, valor: float, categoria_id: int, data: str = None) -> bool:
        """Adiciona uma nova despesa"""
        try:
            if data is None:
                data = datetime.now().strftime("%Y-%m-%d")
            
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO despesas (descricao, valor, categoria_id, data)
                    VALUES (?, ?, ?, ?)
                ''', (descricao, valor, categoria_id, data))
                conn.commit()
            return True
        except Exception as e:
            print(f"Erro ao adicionar despesa: {e}")
            return False
    
    def obter_categorias(self) -> List[Tuple]:
        """Retorna todas as categorias"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT id, nome, limite_mensal FROM categorias ORDER BY nome')
            return cursor.fetchall()
    
    def obter_despesas_mes(self, ano: int, mes: int) -> List[Tuple]:
        """Retorna despesas de um mês específico"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT d.id, d.descricao, d.valor, c.nome, d.data
                FROM despesas d
                JOIN categorias c ON d.categoria_id = c.id
                WHERE strftime('%Y', d.data) = ? AND strftime('%m', d.data) = ?
                ORDER BY d.data DESC
            ''', (str(ano), f"{mes:02d}"))
            return cursor.fetchall()
    
    def obter_gastos_categoria_mes(self, ano: int, mes: int) -> List[Tuple]:
        """Retorna gastos por categoria em um mês"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT c.nome, c.limite_mensal, COALESCE(SUM(d.valor), 0) as gasto_total
                FROM categorias c
                LEFT JOIN despesas d ON c.id = d.categoria_id 
                    AND strftime('%Y', d.data) = ? 
                    AND strftime('%m', d.data) = ?
                GROUP BY c.id, c.nome, c.limite_mensal
                ORDER BY gasto_total DESC
            ''', (str(ano), f"{mes:02d}"))
            return cursor.fetchall()
    
    def atualizar_limite_categoria(self, categoria_id: int, novo_limite: float) -> bool:
        """Atualiza o limite mensal de uma categoria"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    UPDATE categorias SET limite_mensal = ? WHERE id = ?
                ''', (novo_limite, categoria_id))
                conn.commit()
            return True
        except Exception as e:
            print(f"Erro ao atualizar limite: {e}")
            return False
    
    def excluir_despesa(self, despesa_id: int) -> bool:
        """Exclui uma despesa"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('DELETE FROM despesas WHERE id = ?', (despesa_id,))
                conn.commit()
            return True
        except Exception as e:
            print(f"Erro ao excluir despesa: {e}")
            return False