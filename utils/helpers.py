"""
Utilidades e funções auxiliares da aplicação.
"""

import streamlit as st
from datetime import datetime, timedelta
import pandas as pd


def formatar_moeda(valor):
    """
    Formata um valor numérico como moeda brasileira.
    
    Args:
        valor (float): Valor a formatar
        
    Returns:
        str: Valor formatado
    """
    return f"R$ {valor:,.2f}".replace(",", ";").replace(".", ",").replace(";", ".")


def formatar_percentual(valor):
    """
    Formata um valor como percentual.
    
    Args:
        valor (float): Valor entre 0 e 100
        
    Returns:
        str: Valor formatado com símbolo %
    """
    return f"{valor:.1f}%"


def obter_cor_status(status):
    """
    Retorna uma cor baseada no status.
    
    Args:
        status (str): Status da obra ou etapa
        
    Returns:
        str: Cor em formato HTML
    """
    cores = {
        "Planejamento": "#1f77b4",
        "Não Iniciada": "#808080",
        "Em Andamento": "#ff7f0e",
        "Concluída": "#2ca02c",
        "Pausada": "#d62728"
    }
    return cores.get(status, "#000000")


def obter_emoji_status(status):
    """
    Retorna um emoji baseado no status.
    
    Args:
        status (str): Status
        
    Returns:
        str: Emoji apropriado
    """
    emojis = {
        "Planejamento": "📋",
        "Não Iniciada": "⏸️",
        "Em Andamento": "🔄",
        "Concluída": "✅",
        "Pausada": "⏹️"
    }
    return emojis.get(status, "❓")


def calcular_desvio_percentual(valor_previsto, valor_real):
    """
    Calcula o percentual de desvio entre previsto e real.
    
    Args:
        valor_previsto (float): Valor previsto
        valor_real (float): Valor real
        
    Returns:
        float: Percentual de desvio
    """
    if valor_previsto == 0:
        return 0
    return ((valor_real - valor_previsto) / valor_previsto) * 100


def obter_indicador_desvio(desvio_percentual):
    """
    Retorna um indicador visual do desvio.
    
    Args:
        desvio_percentual (float): Percentual de desvio
        
    Returns:
        tuple: (cor, emoji, texto)
    """
    if desvio_percentual < -5:
        return ("green", "✅", "Dentro do orçamento")
    elif desvio_percentual <= 5:
        return ("blue", "✓", "Próximo ao orçamento")
    elif desvio_percentual <= 15:
        return ("orange", "⚠️", "Desvio moderado")
    else:
        return ("red", "❌", "Desvio significativo")


def gerar_dataframe_obras(obras_com_custos):
    """
    Gera um DataFrame formatado com dados das obras.
    
    Args:
        obras_com_custos (list): Lista de dicionários com dados das obras
        
    Returns:
        pd.DataFrame: DataFrame formatado
    """
    data = []
    for obra in obras_com_custos:
        data.append({
            "ID": obra["id"],
            "Nome": obra["nome"],
            "Cliente": obra.get("cliente_nome", "N/A"),
            "Status": obra["status"],
            "Progresso": f"{obra.get('progresso', 0):.0f}%",
            "Custo Previsto": formatar_moeda(obra.get("custo_previsto", 0)),
            "Custo Real": formatar_moeda(obra.get("custo_real", 0)),
            "Desvio": formatar_moeda(obra.get("desvio", 0))
        })
    
    return pd.DataFrame(data)


def inicializar_session_state():
    """
    Inicializa as variáveis de sessão do Streamlit.
    """
    if "pagina_atual" not in st.session_state:
        st.session_state.pagina_atual = "home"
    
    if "obra_selecionada" not in st.session_state:
        st.session_state.obra_selecionada = None
    
    if "cliente_selecionado" not in st.session_state:
        st.session_state.cliente_selecionado = None


def obter_datas_validas(data_inicio, data_fim):
    """
    Valida e normaliza datas.
    
    Args:
        data_inicio: Data de início
        data_fim: Data de fim
        
    Returns:
        tuple: (valido, mensagem)
    """
    try:
        if data_fim < data_inicio:
            return False, "Data de término não pode ser anterior à data de início"
        return True, "OK"
    except Exception as e:
        return False, str(e)


def exportar_para_csv(df, nome_arquivo):
    """
    Prepara um DataFrame para exportação em CSV.
    
    Args:
        df (pd.DataFrame): DataFrame a exportar
        nome_arquivo (str): Nome do arquivo
        
    Returns:
        str: CSV em formato string
    """
    return df.to_csv(index=False, encoding='utf-8-sig')
