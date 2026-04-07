"""
Serviço de gerenciamento de Etapas da Obra.
Implementa operações CRUD para as etapas e acompanhamento.
"""

from database.init_db import get_connection
import sqlite3


class EtapaService:
    """Serviço para operações com etapas da obra."""
    
    TIPOS_ETAPA = ["Construção Civil", "Hidráulica", "Elétrica", "Acabamento"]
    STATUS_ETAPA = ["Não Iniciada", "Em Andamento", "Concluída", "Pausada"]
    
    @staticmethod
    def criar_etapa(obra_id, tipo, data_inicio, data_final_prevista, custo_previsto, observacoes=""):
        """
        Cria uma nova etapa para uma obra.
        
        Args:
            obra_id (int): ID da obra
            tipo (str): Tipo da etapa
            data_inicio (str): Data de início (YYYY-MM-DD)
            data_final_prevista (str): Data final prevista (YYYY-MM-DD)
            custo_previsto (float): Custo previsto
            observacoes (str): Observações
            
        Returns:
            dict: Dados da etapa criada ou erro
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO etapas_obra 
                (obra_id, tipo, data_inicio, data_final_prevista, custo_previsto, observacoes)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (obra_id, tipo, data_inicio, data_final_prevista, custo_previsto, observacoes))
            
            conn.commit()
            etapa_id = cursor.lastrowid
            conn.close()
            
            return {"sucesso": True, "id": etapa_id, "mensagem": "Etapa criada com sucesso!"}
        
        except Exception as e:
            return {"sucesso": False, "erro": str(e)}
    
    @staticmethod
    def obter_etapa(etapa_id):
        """
        Obtém uma etapa por ID.
        
        Args:
            etapa_id (int): ID da etapa
            
        Returns:
            dict: Dados da etapa ou None
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM etapas_obra WHERE id = ?', (etapa_id,))
            etapa = cursor.fetchone()
            conn.close()
            
            return dict(etapa) if etapa else None
        except Exception as e:
            print(f"Erro ao obter etapa: {e}")
            return None
    
    @staticmethod
    def listar_etapas_obra(obra_id):
        """
        Lista todas as etapas de uma obra.
        
        Args:
            obra_id (int): ID da obra
            
        Returns:
            list: Lista de etapas
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM etapas_obra 
                WHERE obra_id = ? 
                ORDER BY data_inicio
            ''', (obra_id,))
            etapas = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return etapas
        except Exception as e:
            print(f"Erro ao listar etapas: {e}")
            return []
    
    @staticmethod
    def atualizar_etapa(etapa_id, tipo, percentual_concluido, data_inicio, 
                       data_final_prevista, data_final_real, custo_previsto, 
                       custo_real, status, observacoes):
        """
        Atualiza uma etapa existente.
        
        Args:
            etapa_id (int): ID da etapa
            tipo (str): Tipo
            percentual_concluido (float): Percentual concluído
            data_inicio (str): Data de início
            data_final_prevista (str): Data final prevista
            data_final_real (str): Data final real
            custo_previsto (float): Custo previsto
            custo_real (float): Custo real
            status (str): Status
            observacoes (str): Observações
            
        Returns:
            dict: Resultado da operação
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE etapas_obra 
                SET tipo = ?, percentual_concluido = ?, data_inicio = ?, 
                    data_final_prevista = ?, data_final_real = ?, 
                    custo_previsto = ?, custo_real = ?, status = ?, 
                    observacoes = ?, data_atualizacao = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (tipo, percentual_concluido, data_inicio, data_final_prevista, 
                  data_final_real, custo_previsto, custo_real, status, observacoes, etapa_id))
            
            conn.commit()
            conn.close()
            
            return {"sucesso": True, "mensagem": "Etapa atualizada com sucesso!"}
        except Exception as e:
            return {"sucesso": False, "erro": str(e)}
    
    @staticmethod
    def deletar_etapa(etapa_id):
        """
        Deleta uma etapa.
        
        Args:
            etapa_id (int): ID da etapa
            
        Returns:
            dict: Resultado da operação
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            # Deleta custos associados
            cursor.execute('DELETE FROM custos WHERE etapa_id = ?', (etapa_id,))
            
            # Deleta a etapa
            cursor.execute('DELETE FROM etapas_obra WHERE id = ?', (etapa_id,))
            
            conn.commit()
            conn.close()
            
            return {"sucesso": True, "mensagem": "Etapa deletada com sucesso!"}
        except Exception as e:
            return {"sucesso": False, "erro": str(e)}
    
    @staticmethod
    def adicionar_custo(obra_id, etapa_id, descricao, valor, tipo, data_lancamento, observacoes=""):
        """
        Adiciona um custo/lançamento financeiro.
        
        Args:
            obra_id (int): ID da obra
            etapa_id (int): ID da etapa (opcional)
            descricao (str): Descrição do custo
            valor (float): Valor
            tipo (str): Tipo (Previsto ou Real)
            data_lancamento (str): Data do lançamento (YYYY-MM-DD)
            observacoes (str): Observações
            
        Returns:
            dict: Resultado da operação
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO custos 
                (obra_id, etapa_id, descricao, valor, tipo, data_lancamento, observacoes)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (obra_id, etapa_id, descricao, valor, tipo, data_lancamento, observacoes))
            
            conn.commit()
            custo_id = cursor.lastrowid
            conn.close()
            
            return {"sucesso": True, "id": custo_id, "mensagem": "Custo adicionado com sucesso!"}
        
        except Exception as e:
            return {"sucesso": False, "erro": str(e)}
    
    @staticmethod
    def listar_custos_obra(obra_id):
        """
        Lista todos os custos de uma obra.
        
        Args:
            obra_id (int): ID da obra
            
        Returns:
            list: Lista de custos
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT c.*, e.tipo as etapa_tipo 
                FROM custos c 
                LEFT JOIN etapas_obra e ON c.etapa_id = e.id 
                WHERE c.obra_id = ? 
                ORDER BY c.data_lancamento DESC
            ''', (obra_id,))
            custos = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return custos
        except Exception as e:
            print(f"Erro ao listar custos: {e}")
            return []
    
    @staticmethod
    def obter_resumo_etapas(obra_id):
        """
        Obtém um resumo das etapas de uma obra.
        
        Args:
            obra_id (int): ID da obra
            
        Returns:
            dict: Resumo com totalizações
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT 
                    COUNT(*) as total_etapas,
                    SUM(CASE WHEN status = 'Concluída' THEN 1 ELSE 0 END) as etapas_concluidas,
                    SUM(CASE WHEN status = 'Em Andamento' THEN 1 ELSE 0 END) as etapas_andamento,
                    AVG(percentual_concluido) as percentual_medio,
                    SUM(custo_previsto) as custo_previsto_total,
                    SUM(custo_real) as custo_real_total
                FROM etapas_obra 
                WHERE obra_id = ?
            ''', (obra_id,))
            
            resultado = cursor.fetchone()
            conn.close()
            
            return {
                "total_etapas": resultado['total_etapas'] or 0,
                "etapas_concluidas": resultado['etapas_concluidas'] or 0,
                "etapas_andamento": resultado['etapas_andamento'] or 0,
                "percentual_medio": round(resultado['percentual_medio'] or 0, 2),
                "custo_previsto_total": resultado['custo_previsto_total'] or 0,
                "custo_real_total": resultado['custo_real_total'] or 0
            }
        except Exception as e:
            print(f"Erro ao obter resumo: {e}")
            return {
                "total_etapas": 0,
                "etapas_concluidas": 0,
                "etapas_andamento": 0,
                "percentual_medio": 0,
                "custo_previsto_total": 0,
                "custo_real_total": 0
            }
