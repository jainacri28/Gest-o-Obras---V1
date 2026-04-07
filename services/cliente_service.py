"""
Serviço de gerenciamento de Clientes.
Implementa operações CRUD para a tabela de clientes.
"""

from database.init_db import get_connection
from datetime import datetime
import sqlite3


class ClienteService:
    """Serviço para operações com clientes."""
    
    @staticmethod
    def criar_cliente(nome, cpf_cnpj, telefone, email, endereco):
        """
        Cria um novo cliente.
        
        Args:
            nome (str): Nome do cliente
            cpf_cnpj (str): CPF ou CNPJ
            telefone (str): Telefone
            email (str): E-mail
            endereco (str): Endereço
            
        Returns:
            dict: Dados do cliente criado ou erro
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO clientes (nome, cpf_cnpj, telefone, email, endereco)
                VALUES (?, ?, ?, ?, ?)
            ''', (nome, cpf_cnpj, telefone, email, endereco))
            
            conn.commit()
            cliente_id = cursor.lastrowid
            conn.close()
            
            return {"sucesso": True, "id": cliente_id, "mensagem": "Cliente criado com sucesso!"}
        
        except sqlite3.IntegrityError as e:
            if "UNIQUE constraint failed" in str(e):
                return {"sucesso": False, "erro": "Cliente com este nome ou CPF/CNPJ já existe!"}
            return {"sucesso": False, "erro": str(e)}
        except Exception as e:
            return {"sucesso": False, "erro": str(e)}
    
    @staticmethod
    def obter_cliente(cliente_id):
        """
        Obtém um cliente por ID.
        
        Args:
            cliente_id (int): ID do cliente
            
        Returns:
            dict: Dados do cliente ou None
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM clientes WHERE id = ?', (cliente_id,))
            cliente = cursor.fetchone()
            conn.close()
            
            return dict(cliente) if cliente else None
        except Exception as e:
            print(f"Erro ao obter cliente: {e}")
            return None
    
    @staticmethod
    def listar_clientes():
        """
        Lista todos os clientes.
        
        Returns:
            list: Lista de clientes
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM clientes ORDER BY nome')
            clientes = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return clientes
        except Exception as e:
            print(f"Erro ao listar clientes: {e}")
            return []
    
    @staticmethod
    def atualizar_cliente(cliente_id, nome, cpf_cnpj, telefone, email, endereco):
        """
        Atualiza um cliente existente.
        
        Args:
            cliente_id (int): ID do cliente
            nome (str): Nome do cliente
            cpf_cnpj (str): CPF ou CNPJ
            telefone (str): Telefone
            email (str): E-mail
            endereco (str): Endereço
            
        Returns:
            dict: Resultado da operação
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE clientes 
                SET nome = ?, cpf_cnpj = ?, telefone = ?, email = ?, 
                    endereco = ?, data_atualizacao = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (nome, cpf_cnpj, telefone, email, endereco, cliente_id))
            
            conn.commit()
            conn.close()
            
            return {"sucesso": True, "mensagem": "Cliente atualizado com sucesso!"}
        
        except sqlite3.IntegrityError as e:
            if "UNIQUE constraint failed" in str(e):
                return {"sucesso": False, "erro": "Nome ou CPF/CNPJ já utilizado!"}
            return {"sucesso": False, "erro": str(e)}
        except Exception as e:
            return {"sucesso": False, "erro": str(e)}
    
    @staticmethod
    def deletar_cliente(cliente_id):
        """
        Deleta um cliente.
        
        Args:
            cliente_id (int): ID do cliente
            
        Returns:
            dict: Resultado da operação
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            # Verifica se há obras associadas
            cursor.execute('SELECT COUNT(*) as count FROM obras WHERE cliente_id = ?', (cliente_id,))
            count = cursor.fetchone()['count']
            
            if count > 0:
                conn.close()
                return {"sucesso": False, "erro": f"Não é possível deletar. Existe(m) {count} obra(s) associada(s)!"}
            
            cursor.execute('DELETE FROM clientes WHERE id = ?', (cliente_id,))
            conn.commit()
            conn.close()
            
            return {"sucesso": True, "mensagem": "Cliente deletado com sucesso!"}
        except Exception as e:
            return {"sucesso": False, "erro": str(e)}
    
    @staticmethod
    def obter_total_clientes():
        """
        Retorna o total de clientes cadastrados.
        
        Returns:
            int: Total de clientes
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) as total FROM clientes')
            total = cursor.fetchone()['total']
            conn.close()
            return total
        except Exception:
            return 0
