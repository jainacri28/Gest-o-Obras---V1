"""
Script para adicionar campos de custo na tabela obras e inserir custos das 10 obras.
Execute uma única vez: python adicionar_custos_obras.py
"""

from database.init_db import get_connection
import sqlite3

# Dados de custos para as 10 obras
custos_obras = [
    {"obra_id": 1, "custo_previsto": 1500000.00, "custo_real": 1450000.00, "progresso": 75},
    {"obra_id": 2, "custo_previsto": 3200000.00, "custo_real": 3100000.00, "progresso": 60},
    {"obra_id": 3, "custo_previsto": 5000000.00, "custo_real": 4950000.00, "progresso": 45},
    {"obra_id": 4, "custo_previsto": 800000.00, "custo_real": 750000.00, "progresso": 90},
    {"obra_id": 5, "custo_previsto": 4500000.00, "custo_real": 0.00, "progresso": 10},
    {"obra_id": 6, "custo_previsto": 2200000.00, "custo_real": 0.00, "progresso": 5},
    {"obra_id": 7, "custo_previsto": 1200000.00, "custo_real": 1050000.00, "progresso": 70},
    {"obra_id": 8, "custo_previsto": 6000000.00, "custo_real": 5500000.00, "progresso": 50},
    {"obra_id": 9, "custo_previsto": 2000000.00, "custo_real": 1950000.00, "progresso": 55},
    {"obra_id": 10, "custo_previsto": 1500000.00, "custo_real": 0.00, "progresso": 15},
]

def adicionar_campos_custo():
    """Adiciona os campos custo_previsto, custo_real e progresso na tabela obras."""
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # Verifica se os campos já existem
        cursor.execute("PRAGMA table_info(obras)")
        colunas = [col[1] for col in cursor.fetchall()]
        
        if "custo_previsto" not in colunas:
            print("Adicionando coluna 'custo_previsto'...")
            cursor.execute("ALTER TABLE obras ADD COLUMN custo_previsto REAL DEFAULT 0")
        
        if "custo_real" not in colunas:
            print("Adicionando coluna 'custo_real'...")
            cursor.execute("ALTER TABLE obras ADD COLUMN custo_real REAL DEFAULT 0")
        
        if "progresso" not in colunas:
            print("Adicionando coluna 'progresso'...")
            cursor.execute("ALTER TABLE obras ADD COLUMN progresso REAL DEFAULT 0")
        
        conn.commit()
        print("✓ Colunas adicionadas com sucesso!")
        
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print("✓ Colunas já existem no banco de dados")
        else:
            print(f"✗ Erro: {e}")
            conn.rollback()
            return False
    finally:
        conn.close()
    
    return True

def inserir_custos():
    """Insere os custos das 10 obras."""
    conn = get_connection()
    cursor = conn.cursor()
    
    sucesso = 0
    falha = 0
    
    print("\nIniciando inserção de custos das obras...")
    print("-" * 70)
    
    try:
        for custo in custos_obras:
            cursor.execute('''
                UPDATE obras 
                SET custo_previsto = ?, custo_real = ?, progresso = ?
                WHERE id = ?
            ''', (custo['custo_previsto'], custo['custo_real'], custo['progresso'], custo['obra_id']))
            
            if cursor.rowcount > 0:
                print(f"✓ Obra ID {custo['obra_id']}: "
                      f"Previsto: R$ {custo['custo_previsto']:,.2f}, "
                      f"Real: R$ {custo['custo_real']:,.2f}, "
                      f"Progresso: {custo['progresso']}%")
                sucesso += 1
            else:
                print(f"✗ Obra ID {custo['obra_id']}: Não encontrada")
                falha += 1
        
        conn.commit()
        print("-" * 70)
        print(f"Inserção concluída!")
        print(f"✓ Sucesso: {sucesso}")
        print(f"✗ Falhas: {falha}")
        print("-" * 70)
        
    except Exception as e:
        print(f"✗ Erro ao inserir custos: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    if adicionar_campos_custo():
        inserir_custos()
