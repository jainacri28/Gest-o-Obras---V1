"""
Página de Acompanhamento de Etapas da Obra.
Permite gerenciar etapas, progresso e custos por etapa.
"""

import streamlit as st
import pandas as pd
from datetime import datetime

from services.obra_service import ObraService
from services.etapa_service import EtapaService
from utils.helpers import formatar_moeda, calcular_desvio_percentual


def renderizar_etapas():
    """Renderiza a página de acompanhamento de etapas."""
    
    st.set_page_config(page_title="Etapas", layout="wide")
    st.title("🔧 Acompanhamento de Etapas")
    st.markdown("---")
    
    obras = ObraService.listar_obras()
    
    if not obras:
        st.info("Nenhuma obra cadastrada. Por favor, crie uma obra primeiro.")
        return
    
    # Abas para organizar funcionalidades
    aba1, aba2, aba3, aba4 = st.tabs([
        "📊 Acompanhamento",
        "➕ Nova Etapa",
        "✏️ Editar Etapa",
        "💰 Custos por Etapa"
    ])
    
    # ============== ABA 1: ACOMPANHAMENTO ==============
    with aba1:
        st.subheader("Acompanhamento de Etapas")
        
        obra_selecionada = st.selectbox(
            "Selecione uma obra:",
            options=[o['nome'] for o in obras],
            key="acompanhamento_obra"
        )
        
        obra = next(o for o in obras if o['nome'] == obra_selecionada)
        etapas = EtapaService.listar_etapas_obra(obra['id'])
        
        if not etapas:
            st.info(f"Nenhuma etapa cadastrada para a obra '{obra['nome']}'. Crie uma nova etapa!")
        else:
            # Sumário das etapas
            resumo = EtapaService.obter_resumo_etapas(obra['id'])
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total de Etapas", resumo['total_etapas'])
            with col2:
                st.metric("Etapas Concluídas", resumo['etapas_concluidas'])
            with col3:
                st.metric("Em Andamento", resumo['etapas_andamento'])
            with col4:
                st.metric("Progresso Médio", f"{resumo['percentual_medio']:.0f}%")
            
            st.markdown("---")
            
            # Tabela detalhada das etapas
            df_etapas = pd.DataFrame([
                {
                    'ID': e['id'],
                    'Tipo': e['tipo'],
                    'Status': e['status'],
                    'Progresso': f"{e['percentual_concluido']:.0f}%",
                    'Início': e['data_inicio'] or 'N/A',
                    'Previsão': e['data_final_prevista'] or 'N/A',
                    'Término Real': e['data_final_real'] or 'N/A',
                    'Custo Previsto': formatar_moeda(e['custo_previsto'] or 0),
                    'Custo Real': formatar_moeda(e['custo_real'] or 0)
                }
                for e in etapas
            ])
            
            st.dataframe(df_etapas, width='stretch', hide_index=True)
            
            # Detalhes por etapa
            st.markdown("---")
            st.subheader("Detalhes da Etapa")
            
            etapa_selecionada = st.selectbox(
                "Selecione uma etapa:",
                options=[f"{e['tipo']} ({e['status']})" for e in etapas],
                key="detalhe_etapa"
            )
            
            etapa = etapas[int(etapa_selecionada.split('(')[0])]
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**Tipo:** {etapa['tipo']}")
                st.write(f"**Status:** {etapa['status']}")
                st.write(f"**Progresso:** {etapa['percentual_concluido']:.0f}%")
                st.write(f"**Cust Previsto:** {formatar_moeda(etapa['custo_previsto'] or 0)}")
            
            with col2:
                st.write(f"**Data Início:** {etapa['data_inicio'] or 'N/A'}")
                st.write(f"**Data Final Prevista:** {etapa['data_final_prevista'] or 'N/A'}")
                st.write(f"**Data Final Real:** {etapa['data_final_real'] or 'N/A'}")
                st.write(f"**Custo Real:** {formatar_moeda(etapa['custo_real'] or 0)}")
            
            if etapa['observacoes']:
                st.write(f"**Observações:** {etapa['observacoes']}")
            
            # Opção de deletar etapa
            st.markdown("---")
            if st.button("🗑️ Deletar Esta Etapa", key="btn_deletar_etapa"):
                resultado = EtapaService.deletar_etapa(etapa['id'])
                if resultado['sucesso']:
                    st.success(resultado['mensagem'])
                    st.rerun()
                else:
                    st.error(resultado['erro'])
    
    # ============== ABA 2: NOVA ETAPA ==============
    with aba2:
        st.subheader("Criar Nova Etapa")
        
        obra_selecionada = st.selectbox(
            "Selecione uma obra:",
            options=[o['nome'] for o in obras],
            key="nova_etapa_obra"
        )
        
        with st.form(key="form_nova_etapa"):
            col1, col2 = st.columns(2)
            
            with col1:
                tipo = st.selectbox(
                    "Tipo de Etapa *",
                    options=EtapaService.TIPOS_ETAPA,
                    key="tipo_etapa"
                )
            
            with col2:
                status = st.selectbox(
                    "Status Inicial",
                    options=EtapaService.STATUS_ETAPA,
                    key="status_etapa"
                )
            
            col1, col2 = st.columns(2)
            
            with col1:
                data_inicio = st.date_input("Data de Início")
            with col2:
                data_final_prevista = st.date_input("Data Final Prevista *")
            
            col1, col2 = st.columns(2)
            
            with col1:
                custo_previsto = st.number_input(
                    "Custo Previsto (R$)",
                    min_value=0.0,
                    step=100.0,
                    key="custo_etapa"
                )
            
            with col2:
                percentual = st.slider(
                    "Progresso Inicial (%)",
                    min_value=0,
                    max_value=100,
                    value=0,
                    key="percentual_etapa"
                )
            
            observacoes = st.text_area(
                "Observações",
                placeholder="Adicione observações sobre esta etapa...",
                key="obs_etapa"
            )
            
            st.markdown("**Campos obrigatórios marcados com * ")
            
            if st.form_submit_button("✅ Criar Etapa"):
                if data_final_prevista < data_inicio:
                    st.error("Data final não pode ser anterior à data de início!")
                else:
                    obra_id = next(o['id'] for o in obras if o['nome'] == obra_selecionada)
                    
                    resultado = EtapaService.criar_etapa(
                        obra_id=obra_id,
                        tipo=tipo,
                        data_inicio=str(data_inicio),
                        data_final_prevista=str(data_final_prevista),
                        custo_previsto=custo_previsto,
                        observacoes=observacoes.strip() if observacoes else None
                    )
                    
                    if resultado['sucesso']:
                        # Atualiza a etapa com os dados iniciais
                        etapa_id = resultado['id']
                        EtapaService.atualizar_etapa(
                            etapa_id=etapa_id,
                            tipo=tipo,
                            percentual_concluido=percentual,
                            data_inicio=str(data_inicio),
                            data_final_prevista=str(data_final_prevista),
                            data_final_real=None,
                            custo_previsto=custo_previsto,
                            custo_real=0,
                            status=status,
                            observacoes=observacoes.strip() if observacoes else None
                        )
                        
                        st.success(resultado['mensagem'])
                        st.balloons()
                    else:
                        st.error(f"Erro: {resultado['erro']}")
    
    # ============== ABA 3: EDITAR ETAPA ==============
    with aba3:
        st.subheader("Editar Etapa")
        
        obra_selecionada = st.selectbox(
            "Selecione uma obra:",
            options=[o['nome'] for o in obras],
            key="editar_etapa_obra"
        )
        
        obra = next(o for o in obras if o['nome'] == obra_selecionada)
        etapas = EtapaService.listar_etapas_obra(obra['id'])
        
        if not etapas:
            st.info("Nenhuma etapa cadastrada para esta obra.")
        else:
            etapa_selecionada = st.selectbox(
                "Selecione uma etapa:",
                options=[f"{e['tipo']} ({e['status']})" for e in etapas],
                key="editar_select_etapa"
            )
            
            etapa_idx = [f"{e['tipo']} ({e['status']})" for e in etapas].index(etapa_selecionada)
            etapa = etapas[etapa_idx]
            
            with st.form(key="form_editar_etapa"):
                col1, col2 = st.columns(2)
                
                with col1:
                    tipo = st.selectbox(
                        "Tipo de Etapa *",
                        options=EtapaService.TIPOS_ETAPA,
                        index=EtapaService.TIPOS_ETAPA.index(etapa['tipo']),
                        key="editar_tipo_etapa"
                    )
                
                with col2:
                    status = st.selectbox(
                        "Status",
                        options=EtapaService.STATUS_ETAPA,
                        index=EtapaService.STATUS_ETAPA.index(etapa['status']),
                        key="editar_status_etapa"
                    )
                
                col1, col2 = st.columns(2)
                
                with col1:
                    data_inicio = st.date_input(
                        "Data de Início",
                        value=datetime.strptime(etapa['data_inicio'], '%Y-%m-%d').date() if etapa['data_inicio'] else None
                    )
                with col2:
                    data_final_prevista = st.date_input(
                        "Data Final Prevista *",
                        value=datetime.strptime(etapa['data_final_prevista'], '%Y-%m-%d').date() if etapa['data_final_prevista'] else None
                    )
                
                col1, col2 = st.columns(2)
                
                with col1:
                    data_final_real = st.date_input(
                        "Data Final Real",
                        value=datetime.strptime(etapa['data_final_real'], '%Y-%m-%d').date() if etapa['data_final_real'] else None
                    )
                with col2:
                    percentual = st.slider(
                        "Progresso (%)",
                        min_value=0,
                        max_value=100,
                        value=int(etapa['percentual_concluido']),
                        key="editar_percentual_etapa"
                    )
                
                col1, col2 = st.columns(2)
                
                with col1:
                    custo_previsto = st.number_input(
                        "Custo Previsto (R$)",
                        min_value=0.0,
                        value=float(etapa['custo_previsto'] or 0),
                        step=100.0,
                        key="editar_custo_previsto"
                    )
                
                with col2:
                    custo_real = st.number_input(
                        "Custo Real (R$)",
                        min_value=0.0,
                        value=float(etapa['custo_real'] or 0),
                        step=100.0,
                        key="editar_custo_real"
                    )
                
                observacoes = st.text_area(
                    "Observações",
                    value=etapa['observacoes'] or "",
                    key="editar_obs_etapa"
                )
                
                if st.form_submit_button("✅ Atualizar Etapa"):
                    if data_final_prevista < data_inicio:
                        st.error("Data final não pode ser anterior à data de início!")
                    else:
                        resultado = EtapaService.atualizar_etapa(
                            etapa_id=etapa['id'],
                            tipo=tipo,
                            percentual_concluido=percentual,
                            data_inicio=str(data_inicio),
                            data_final_prevista=str(data_final_prevista),
                            data_final_real=str(data_final_real) if data_final_real else None,
                            custo_previsto=custo_previsto,
                            custo_real=custo_real,
                            status=status,
                            observacoes=observacoes.strip() if observacoes else None
                        )
                        
                        if resultado['sucesso']:
                            st.success(resultado['mensagem'])
                            st.rerun()
                        else:
                            st.error(f"Erro: {resultado['erro']}")
    
    # ============== ABA 4: CUSTOS POR ETAPA ==============
    with aba4:
        st.subheader("Resumo de Custos por Etapa")
        
        obra_selecionada = st.selectbox(
            "Selecione uma obra:",
            options=[o['nome'] for o in obras],
            key="custos_etapa_obra"
        )
        
        obra = next(o for o in obras if o['nome'] == obra_selecionada)
        etapas = EtapaService.listar_etapas_obra(obra['id'])
        
        if not etapas:
            st.info("Nenhuma etapa cadastrada para esta obra.")
        else:
            # Resumo de custos
            resumo = EtapaService.obter_resumo_etapas(obra['id'])
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Custo Previsto Total", formatar_moeda(resumo['custo_previsto_total']))
            with col2:
                st.metric("Custo Real Total", formatar_moeda(resumo['custo_real_total']))
            with col3:
                desvio = resumo['custo_real_total'] - resumo['custo_previsto_total']
                st.metric("Desvio Total", formatar_moeda(desvio))
            
            st.markdown("---")
            
            # Tabela de custos por etapa
            df_custos = pd.DataFrame([
                {
                    'Tipo': e['tipo'],
                    'Status': e['status'],
                    'Custo Previsto': formatar_moeda(e['custo_previsto'] or 0),
                    'Custo Real': formatar_moeda(e['custo_real'] or 0),
                    'Desvio': formatar_moeda((e['custo_real'] or 0) - (e['custo_previsto'] or 0)),
                    'Desvio %': f"{calcular_desvio_percentual(e['custo_previsto'] or 0, e['custo_real'] or 0):.1f}%"
                }
                for e in etapas
            ])
            
            st.dataframe(df_custos, width='stretch', hide_index=True)


if __name__ == "__main__":
    renderizar_etapas()
