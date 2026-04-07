"""
Serviço de gerenciamento de Obras.
Implementa operações CRUD para a tabela de obras.
"""

from database.init_db import get_connection
from datetime import datetime
import sqlite3


class ObraService:
    """Serviço para operações com obras."""
    
    @staticmethod
    def criar_obra(nome, local, descricao, cliente_id, data_inicio, data_prevista_entrega, status="Planejamento", observacoes=""):
        """
        Cria uma nova obra.
        
        Args:
            nome (str): Nome da obra
            local (str): Local da obra
            descricao (str): Descrição
            cliente_id (int): ID do cliente
            data_inicio (str): Data de início (YYYY-MM-DD)
            data_prevista_entrega (str): Data prevista de entrega (YYYY-MM-DD)
            status (str): Status da obra
            observacoes (str): Observações
            
        Returns:
            dict: Dados da obra criada ou erro
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO obras (nome, local, descricao, cliente_id, data_inicio, 
                                  data_prevista_entrega, status, observacoes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (nome, local, descricao, cliente_id, data_inicio, 
                  data_prevista_entrega, status, observacoes))
            
            conn.commit()
            obra_id = cursor.lastrowid
            conn.close()
            
            return {"sucesso": True, "id": obra_id, "mensagem": "Obra criada com sucesso!"}
        
        except Exception as e:
            return {"sucesso": False, "erro": str(e)}
    
    @staticmethod
    def obter_obra(obra_id):
        """
        Obtém uma obra por ID.
        
        Args:
            obra_id (int): ID da obra
            
        Returns:
            dict: Dados da obra ou None
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT o.*, c.nome as cliente_nome 
                FROM obras o 
                LEFT JOIN clientes c ON o.cliente_id = c.id 
                WHERE o.id = ?
            ''', (obra_id,))
            obra = cursor.fetchone()
            conn.close()
            
            return dict(obra) if obra else None
        except Exception as e:
            print(f"Erro ao obter obra: {e}")
            return None
    
    @staticmethod
    def listar_obras(cliente_id=None, status=None):
        """
        Lista obras com filtros opcionais.
        
        Args:
            cliente_id (int): Filtrar por cliente (opcional)
            status (str): Filtrar por status (opcional)
            
        Returns:
            list: Lista de obras
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            query = '''
                SELECT o.*, c.nome as cliente_nome 
                FROM obras o 
                LEFT JOIN clientes c ON o.cliente_id = c.id 
                WHERE 1=1
            '''
            params = []
            
            if cliente_id:
                query += ' AND o.cliente_id = ?'
                params.append(cliente_id)
            
            if status:
                query += ' AND o.status = ?'
                params.append(status)
            
            query += ' ORDER BY o.data_criacao DESC'
            
            cursor.execute(query, params)
            obras = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return obras
        except Exception as e:
            print(f"Erro ao listar obras: {e}")
            return []
    
    @staticmethod
    def atualizar_obra(obra_id, nome, local, descricao, cliente_id, data_inicio, 
                      data_prevista_entrega, status, observacoes):
        """
        Atualiza uma obra existente.
        
        Args:
            obra_id (int): ID da obra
            nome (str): Nome da obra
            local (str): Local
            descricao (str): Descrição
            cliente_id (int): ID do cliente
            data_inicio (str): Data de início
            data_prevista_entrega (str): Data prevista
            status (str): Status
            observacoes (str): Observações
            
        Returns:
            dict: Resultado da operação
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE obras 
                SET nome = ?, local = ?, descricao = ?, cliente_id = ?, 
                    data_inicio = ?, data_prevista_entrega = ?, status = ?, 
                    observacoes = ?, data_atualizacao = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (nome, local, descricao, cliente_id, data_inicio, 
                  data_prevista_entrega, status, observacoes, obra_id))
            
            conn.commit()
            conn.close()
            
            return {"sucesso": True, "mensagem": "Obra atualizada com sucesso!"}
        except Exception as e:
            return {"sucesso": False, "erro": str(e)}
    
    @staticmethod
    def deletar_obra(obra_id):
        """
        Deleta uma obra e suas etapas associadas.
        
        Args:
            obra_id (int): ID da obra
            
        Returns:
            dict: Resultado da operação
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            # Deleta custos associados
            cursor.execute('DELETE FROM custos WHERE obra_id = ?', (obra_id,))
            
            # Deleta etapas associadas (cascata automática por FK)
            cursor.execute('DELETE FROM etapas_obra WHERE obra_id = ?', (obra_id,))
            
            # Deleta a obra
            cursor.execute('DELETE FROM obras WHERE id = ?', (obra_id,))
            
            conn.commit()
            conn.close()
            
            return {"sucesso": True, "mensagem": "Obra deletada com sucesso!"}
        except Exception as e:
            return {"sucesso": False, "erro": str(e)}
    
    @staticmethod
    def obter_total_obras():
        """Retorna o total de obras cadastradas."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) as total FROM obras')
            total = cursor.fetchone()['total']
            conn.close()
            return total
        except Exception:
            return 0
    
    @staticmethod
    def obter_obras_por_status(status):
        """Retorna o total de obras por status."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) as total FROM obras WHERE status = ?', (status,))
            total = cursor.fetchone()['total']
            conn.close()
            return total
        except Exception:
            return 0
    
    @staticmethod
    def obter_custos_obra(obra_id):
        """
        Calcula custos previsto e real de uma obra.
        
        Args:
            obra_id (int): ID da obra
            
        Returns:
            dict: Dicionário com custo_previsto, custo_real e desvio
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            # Soma dos custos previstos das etapas
            cursor.execute('''
                SELECT SUM(custo_previsto) as total FROM etapas_obra 
                WHERE obra_id = ?
            ''', (obra_id,))
            custo_previsto = cursor.fetchone()['total'] or 0.0
            
            # Soma dos custos reais das etapas
            cursor.execute('''
                SELECT SUM(custo_real) as total FROM etapas_obra 
                WHERE obra_id = ?
            ''', (obra_id,))
            custo_real = cursor.fetchone()['total'] or 0.0
            
            conn.close()
            
            desvio = custo_real - custo_previsto
            percentual_desvio = (desvio / custo_previsto * 100) if custo_previsto > 0 else 0
            
            return {
                "custo_previsto": custo_previsto,
                "custo_real": custo_real,
                "desvio": desvio,
                "percentual_desvio": percentual_desvio
            }
        except Exception as e:
            print(f"Erro ao calcular custos: {e}")
            return {
                "custo_previsto": 0,
                "custo_real": 0,
                "desvio": 0,
                "percentual_desvio": 0
            }
    
    @staticmethod
    def obter_progresso_obra(obra_id):
        """
        Calcula o percentual médio de progresso de uma obra.
        
        Args:
            obra_id (int): ID da obra
            
        Returns:
            float: Percentual médio de conclusão
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT AVG(percentual_concluido) as media FROM etapas_obra 
                WHERE obra_id = ?
            ''', (obra_id,))
            media = cursor.fetchone()['media'] or 0
            conn.close()
            
            return round(media, 2)
        except Exception:
            return 0
