"""
Módulo de inicialização do banco de dados SQLite.
Cria as tabelas necessárias se não existirem.
"""

import sqlite3
import os
from pathlib import Path

# Define o caminho do banco de dados
DB_PATH = Path(__file__).parent.parent / "obras.db"


def get_connection():
    """
    Retorna uma conexão com o banco de dados SQLite.
    
    Returns:
        sqlite3.Connection: Conexão com o banco de dados
    """
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row  # Permite acessar colunas por nome
    return conn


def init_database():
    """
    Inicializa o banco de dados criando as tabelas se não existirem.
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # Tabela de Clientes
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT UNIQUE NOT NULL,
                cpf_cnpj TEXT UNIQUE NOT NULL,
                telefone TEXT,
                email TEXT,
                endereco TEXT,
                data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabela de Obras
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS obras (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                local TEXT NOT NULL,
                descricao TEXT,
                cliente_id INTEGER NOT NULL,
                data_inicio DATE NOT NULL,
                data_prevista_entrega DATE NOT NULL,
                status TEXT NOT NULL DEFAULT 'Planejamento',
                observacoes TEXT,
                data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (cliente_id) REFERENCES clientes(id)
            )
        ''')
        
        # Tabela de Etapas da Obra
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS etapas_obra (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                obra_id INTEGER NOT NULL,
                tipo TEXT NOT NULL,
                percentual_concluido REAL DEFAULT 0,
                data_inicio DATE,
                data_final_prevista DATE,
                data_final_real DATE,
                custo_previsto REAL DEFAULT 0,
                custo_real REAL DEFAULT 0,
                status TEXT NOT NULL DEFAULT 'Não Iniciada',
                observacoes TEXT,
                data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (obra_id) REFERENCES obras(id) ON DELETE CASCADE
            )
        ''')
        
        # Tabela de Custos/Lançamentos Financeiros
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS custos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                obra_id INTEGER NOT NULL,
                etapa_id INTEGER,
                descricao TEXT NOT NULL,
                valor REAL NOT NULL,
                tipo TEXT NOT NULL,
                data_lancamento DATE NOT NULL,
                observacoes TEXT,
                data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (obra_id) REFERENCES obras(id) ON DELETE CASCADE,
                FOREIGN KEY (etapa_id) REFERENCES etapas_obra(id) ON DELETE SET NULL
            )
        ''')
        
        conn.commit()
        print("✓ Banco de dados inicializado com sucesso!")
        
    except sqlite3.Error as e:
        print(f"✗ Erro ao inicializar banco de dados: {e}")
        conn.rollback()
    finally:
        conn.close()


if __name__ == "__main__":
    init_database()
