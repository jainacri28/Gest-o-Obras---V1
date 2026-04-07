"""
Página de Dashboard Gerencial.
Exibe indicadores, gráficos e métricas de desempenho.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

from services.obra_service import ObraService
from services.cliente_service import ClienteService
from services.etapa_service import EtapaService
from utils.helpers import (
    formatar_moeda, formatar_percentual, obter_cor_status, 
    obter_emoji_status, calcular_desvio_percentual
)


def renderizar_dashboard():
    """Renderiza a página do dashboard."""
    
    st.set_page_config(page_title="Dashboard", layout="wide")
    st.title("📊 Dashboard Gerencial")
    st.markdown("---")
    
    # Carrega dados
    obras = ObraService.listar_obras()
    clientes = ClienteService.listar_clientes()
    
    if not obras:
        st.info("📭 Nenhuma obra cadastrada ainda. Acesse a seção de Obras para criar uma nova.")
        return
    
    # Adiciona dados agregados às obras
    for obra in obras:
        custos = ObraService.obter_custos_obra(obra['id'])
        progresso = ObraService.obter_progresso_obra(obra['id'])
        obra.update(custos)
        obra['progresso'] = progresso
    
    # ============== INDICADORES PRINCIPAIS ==============
    st.subheader("📈 Indicadores Principais")
    
    col1, col2, col3, col4 = st.columns(4)
    
    total_obras = len(obras)
    obras_andamento = len([o for o in obras if o['status'] == 'Em Andamento'])
    obras_concluidas = len([o for o in obras if o['status'] == 'Concluída'])
    custo_previsto_total = sum(o['custo_previsto'] for o in obras)
    custo_real_total = sum(o['custo_real'] for o in obras)
    desvio_total = custo_real_total - custo_previsto_total
    progresso_medio = sum(o['progresso'] for o in obras) / len(obras) if obras else 0
    
    with col1:
        st.metric(
            label="Total de Obras",
            value=total_obras,
            delta=f"{obras_andamento} em andamento",
            delta_color="normal"
        )
    
    with col2:
        st.metric(
            label="Obras Concluídas",
            value=obras_concluidas,
            delta=f"{(obras_concluidas/total_obras*100):.0f}%",
            delta_color="normal"
        )
    
    with col3:
        st.metric(
            label="Custo Previsto",
            value=formatar_moeda(custo_previsto_total),
            delta="Total orçado",
            delta_color="off"
        )
    
    with col4:
        desvio_percentual = calcular_desvio_percentual(custo_previsto_total, custo_real_total)
        cor_delta = "normal" if desvio_percentual <= 0 else "inverse"
        st.metric(
            label="Desvio de Custo",
            value=formatar_moeda(desvio_total),
            delta=formatar_percentual(desvio_percentual),
            delta_color=cor_delta
        )
    
    # ============== PROGRESSO MÉDIO ==============
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(
            label="Progresso Médio das Obras",
            value=formatar_percentual(progresso_medio)
        )
    
    with col2:
        st.metric(
            label="Custo Real Total",
            value=formatar_moeda(custo_real_total),
            delta=formatar_moeda(desvio_total),
            delta_color="inverse" if desvio_total > 0 else "normal"
        )
    
    st.markdown("---")
    
    # ============== GRÁFICOS ==============
    st.subheader("📉 Análises Visuais")
    
    col1, col2 = st.columns(2)
    
    # Gráfico de Pizza - Status das Obras
    with col1:
        status_counts = {}
        for obra in obras:
            status = obra['status']
            status_counts[status] = status_counts.get(status, 0) + 1
        
        if status_counts:
            fig_status = px.pie(
                values=list(status_counts.values()),
                names=list(status_counts.keys()),
                title="Distribuição de Obras por Status",
                color_discrete_map={
                    "Planejamento": "#1f77b4",
                    "Em Andamento": "#ff7f0e",
                    "Concluída": "#2ca02c",
                    "Pausada": "#d62728"
                }
            )
            st.plotly_chart(fig_status, use_container_width=True)
    
    # Gráfico de Barras - Custo Previsto vs Real
    with col2:
        top_obras = sorted(obras, key=lambda x: x['custo_real'], reverse=True)[:5]
        
        df_custos = pd.DataFrame({
            'Obra': [o['nome'][:15] for o in top_obras],
            'Previsto': [o['custo_previsto'] for o in top_obras],
            'Real': [o['custo_real'] for o in top_obras]
        })
        
        fig_custos = px.bar(
            df_custos,
            x='Obra',
            y=['Previsto', 'Real'],
            barmode='group',
            title="Top 5 Obras - Custo Previsto vs Real",
            labels={'value': 'Valor (R$)', 'variable': 'Tipo'}
        )
        st.plotly_chart(fig_custos, use_container_width=True)
    
    # ============== PROGRESSO DAS OBRAS ==============
    st.markdown("---")
    st.subheader("🚀 Progresso das Obras")
    
    obras_ordenadas = sorted(obras, key=lambda x: x['progresso'], reverse=True)
    
    fig_progresso = px.bar(
        x=[o['nome'][:20] for o in obras_ordenadas],
        y=[o['progresso'] for o in obras_ordenadas],
        title="Percentual de Avanço das Obras",
        labels={'x': 'Obra', 'y': 'Progresso (%)'},
        color=[o['progresso'] for o in obras_ordenadas],
        color_continuous_scale='Greens'
    )
    fig_progresso.update_layout(height=400)
    st.plotly_chart(fig_progresso, use_container_width=True)
    
    # ============== DESVIO DE CUSTO ==============
    st.markdown("---")
    st.subheader("💰 Ranking de Desvio de Custo")
    
    obras_desvio = []
    for obra in obras:
        desvio_pct = calcular_desvio_percentual(obra['custo_previsto'], obra['custo_real'])
        obras_desvio.append({
            'nome': obra['nome'],
            'desvio': desvio_pct,
            'valor_desvio': obra['desvio']
        })
    
    obras_desvio = sorted(obras_desvio, key=lambda x: x['desvio'], reverse=True)[:10]
    
    if obras_desvio:
        fig_desvio = px.bar(
            x=[o['desvio'] for o in obras_desvio],
            y=[o['nome'][:25] for o in obras_desvio],
            orientation='h',
            title="Top 10 Obras com Maior Desvio de Custo",
            labels={'x': 'Desvio (%)', 'y': 'Obra'},
            color=[o['desvio'] for o in obras_desvio],
            color_continuous_scale='Reds'
        )
        fig_desvio.update_layout(height=400)
        st.plotly_chart(fig_desvio, use_container_width=True)
    
    # ============== INDICADORES POR ETAPA ==============
    st.markdown("---")
    st.subheader("🔧 Indicadores por Tipo de Etapa")
    
    resumo_etapas = {}
    for tipo_etapa in EtapaService.TIPOS_ETAPA:
        resumo_etapas[tipo_etapa] = {
            'total': 0,
            'concluidas': 0,
            'andamento': 0,
            'custo_previsto': 0,
            'custo_real': 0
        }
    
    for obra in obras:
        etapas = EtapaService.listar_etapas_obra(obra['id'])
        for etapa in etapas:
            tipo = etapa['tipo']
            if tipo in resumo_etapas:
                resumo_etapas[tipo]['total'] += 1
                resumo_etapas[tipo]['custo_previsto'] += etapa['custo_previsto'] or 0
                resumo_etapas[tipo]['custo_real'] += etapa['custo_real'] or 0
                
                if etapa['status'] == 'Concluída':
                    resumo_etapas[tipo]['concluidas'] += 1
                elif etapa['status'] == 'Em Andamento':
                    resumo_etapas[tipo]['andamento'] += 1
    
    col1, col2, col3, col4 = st.columns(4)
    
    cols = [col1, col2, col3, col4]
    for idx, (tipo, dados) in enumerate(resumo_etapas.items()):
        with cols[idx]:
            st.markdown(f"**{tipo}**")
            st.markdown(f"Total: `{dados['total']}`")
            st.markdown(f"Concluídas: `{dados['concluidas']}`")
            st.markdown(f"Em Andamento: `{dados['andamento']}`")
            if dados['total'] > 0:
                percentual = (dados['concluidas'] / dados['total']) * 100
                st.markdown(f"Taxa Conclusão: `{percentual:.0f}%`")
    
    # ============== TABELA DETALHADA ==============
    st.markdown("---")
    st.subheader("📋 Detalhes das Obras")
    
    df_obras = pd.DataFrame([
        {
            'ID': o['id'],
            'Nome': o['nome'],
            'Cliente': o.get('cliente_nome', 'N/A'),
            'Status': o['status'],
            'Progresso': f"{o['progresso']:.0f}%",
            'Custo Previsto': formatar_moeda(o['custo_previsto']),
            'Custo Real': formatar_moeda(o['custo_real']),
            'Desvio': formatar_moeda(o['desvio']),
            'Desvio %': f"{calcular_desvio_percentual(o['custo_previsto'], o['custo_real']):.1f}%"
        }
        for o in obras
    ])
    
    st.dataframe(df_obras, width='stretch', hide_index=True)


if __name__ == "__main__":
    renderizar_dashboard()
