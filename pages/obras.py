"""
Página de Gerenciamento de Obras.
Permite CRUD de obras e gestão de custos.
"""

import streamlit as st
import pandas as pd
from datetime import datetime

from services.obra_service import ObraService
from services.cliente_service import ClienteService
from utils.helpers import formatar_moeda, calcular_desvio_percentual


def renderizar_obras():
    """Renderiza a página de gerenciamento de obras."""
    
    st.set_page_config(page_title="Obras", layout="wide")
    st.title("🏗️ Gerenciamento de Obras")
    st.markdown("---")
    
    # Abas para organizar funcionalidades
    aba1, aba2, aba3, aba4 = st.tabs([
        "📋 Listar Obras", 
        "➕ Nova Obra", 
        "✏️ Editar Obra",
        "💰 Custos"
    ])
    
    # ============== ABA 1: LISTAR OBRAS ==============
    with aba1:
        st.subheader("Lista de Obras")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            filtro_cliente = st.selectbox(
                "Filtrar por Cliente (opcional):",
                options=["Todos"] + [c['nome'] for c in ClienteService.listar_clientes()],
                key="filtro_cliente_obras"
            )
        
        with col2:
            filtro_status = st.multiselect(
                "Filtrar por Status (opcional):",
                options=["Planejamento", "Em Andamento", "Concluída", "Pausada"],
                key="filtro_status_obras"
            )
        
        with col3:
            st.write("")  # Espaço vazio para alinhamento
        
        # Obtém obras com filtros
        obras = ObraService.listar_obras()
        
        # Aplica filtros
        if filtro_cliente != "Todos":
            cliente_id = next(c['id'] for c in ClienteService.listar_clientes() if c['nome'] == filtro_cliente)
            obras = [o for o in obras if o['cliente_id'] == cliente_id]
        
        if filtro_status:
            obras = [o for o in obras if o['status'] in filtro_status]
        
        if not obras:
            st.info("Nenhuma obra encontrada com os filtros selecionados.")
        else:
            # Adiciona dados calculados
            for obra in obras:
                custos = ObraService.obter_custos_obra(obra['id'])
                progresso = ObraService.obter_progresso_obra(obra['id'])
                obra.update(custos)
                obra['progresso'] = progresso
            
            # Exibe métricas
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total de Obras", len(obras))
            with col2:
                obras_andamento = len([o for o in obras if o['status'] == 'Em Andamento'])
                st.metric("Em Andamento", obras_andamento)
            with col3:
                obras_concluidas = len([o for o in obras if o['status'] == 'Concluída'])
                st.metric("Concluídas", obras_concluidas)
            with col4:
                custo_total = sum(o['custo_real'] for o in obras)
                st.metric("Custo Total", formatar_moeda(custo_total))
            
            st.markdown("---")
            
            # Cria DataFrame para exibição
            df = pd.DataFrame([
                {
                    'ID': o['id'],
                    'Nome': o['nome'],
                    'Cliente': o.get('cliente_nome', 'N/A'),
                    'Local': o['local'],
                    'Status': o['status'],
                    'Progresso': f"{o['progresso']:.0f}%",
                    'Início': o['data_inicio'],
                    'Previsão': o['data_prevista_entrega'],
                    'Custo Previsto': formatar_moeda(o['custo_previsto']),
                    'Custo Real': formatar_moeda(o['custo_real'])
                }
                for o in obras
            ])
            
            st.dataframe(df, width='stretch', hide_index=True)
            
            # Opção de visualizar detalhes e deletar
            st.markdown("---")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("👁️ Visualizar Detalhes")
                obra_selecionada = st.selectbox(
                    "Selecione uma obra:",
                    options=[o['nome'] for o in obras],
                    key="visualizar_obra"
                )
                
                if st.button("📖 Ver Detalhes", key="btn_ver_obra"):
                    obra = next(o for o in obras if o['nome'] == obra_selecionada)
                    st.write(f"**ID:** {obra['id']}")
                    st.write(f"**Nome:** {obra['nome']}")
                    st.write(f"**Cliente:** {obra.get('cliente_nome', 'N/A')}")
                    st.write(f"**Local:** {obra['local']}")
                    st.write(f"**Descrição:** {obra['descricao'] or 'N/A'}")
                    st.write(f"**Status:** {obra['status']}")
                    st.write(f"**Data de Início:** {obra['data_inicio']}")
                    st.write(f"**Data Prevista:** {obra['data_prevista_entrega']}")
                    st.write(f"**Progresso:** {obra['progresso']:.0f}%")
                    st.write(f"**Custo Previsto:** {formatar_moeda(obra['custo_previsto'])}")
                    st.write(f"**Custo Real:** {formatar_moeda(obra['custo_real'])}")
                    st.write(f"**Desvio:** {formatar_moeda(obra['desvio'])}")
                    st.write(f"**Desvio %:** {calcular_desvio_percentual(obra['custo_previsto'], obra['custo_real']):.1f}%")
                    st.write(f"**Observações:** {obra['observacoes'] or 'N/A'}")
            
            with col2:
                st.subheader("🗑️ Deletar Obra")
                obra_deletar = st.selectbox(
                    "Selecione uma obra para deletar:",
                    options=[o['nome'] for o in obras],
                    key="deletar_obra"
                )
                
                if st.button("🗑️ Deletar Obra", key="btn_deletar_obra"):
                    obra_id = next(o['id'] for o in obras if o['nome'] == obra_deletar)
                    resultado = ObraService.deletar_obra(obra_id)
                    
                    if resultado['sucesso']:
                        st.success(resultado['mensagem'])
                        st.rerun()
                    else:
                        st.error(resultado['erro'])
    
    # ============== ABA 2: NOVA OBRA ==============
    with aba2:
        st.subheader("Cadastrar Nova Obra")
        
        clientes = ClienteService.listar_clientes()
        
        if not clientes:
            st.warning("⚠️ Nenhum cliente cadastrado! Por favor, cadastre um cliente primeiro.")
        else:
            with st.form(key="form_nova_obra"):
                nome = st.text_input("Nome da Obra *", placeholder="Ex: Prédio Comercial Centro")
                local = st.text_input("Local/Endereço da Obra *", placeholder="Ex: Rua X, nº 100, São Paulo")
                descricao = st.text_area("Descrição", placeholder="Descreva brevemente a obra...")
                
                col1, col2 = st.columns(2)
                with col1:
                    cliente_nome = st.selectbox(
                        "Cliente *",
                        options=[c['nome'] for c in clientes],
                        key="select_cliente_obra"
                    )
                
                with col2:
                    status = st.selectbox(
                        "Status Inicial",
                        options=["Planejamento", "Em Andamento", "Concluída", "Pausada"],
                        key="status_nova_obra"
                    )
                
                col1, col2 = st.columns(2)
                with col1:
                    data_inicio = st.date_input("Data de Início *")
                with col2:
                    data_entrega = st.date_input("Data Prevista de Entrega *")
                
                observacoes = st.text_area("Observações Gerais", placeholder="Adicione observações sobre a obra...")
                
                st.markdown("**Campos obrigatórios marcados com * ")
                
                if st.form_submit_button("✅ Cadastrar Obra"):
                    if not nome or not local or not cliente_nome:
                        st.error("Por favor, preencha os campos obrigatórios!")
                    elif data_entrega < data_inicio:
                        st.error("Data de entrega não pode ser anterior à data de início!")
                    else:
                        cliente_id = next(c['id'] for c in clientes if c['nome'] == cliente_nome)
                        
                        resultado = ObraService.criar_obra(
                            nome=nome.strip(),
                            local=local.strip(),
                            descricao=descricao.strip() if descricao else "",
                            cliente_id=cliente_id,
                            data_inicio=str(data_inicio),
                            data_prevista_entrega=str(data_entrega),
                            status=status,
                            observacoes=observacoes.strip() if observacoes else ""
                        )
                        
                        if resultado['sucesso']:
                            st.success(f"{resultado['mensagem']}")
                            st.balloons()
                        else:
                            st.error(f"Erro: {resultado['erro']}")
    
    # ============== ABA 3: EDITAR OBRA ==============
    with aba3:
        st.subheader("Editar Obra")
        
        obras = ObraService.listar_obras()
        clientes = ClienteService.listar_clientes()
        
        if not obras:
            st.info("Nenhuma obra cadastrada para editar.")
        else:
            obra_nome = st.selectbox(
                "Selecione uma obra para editar:",
                options=[o['nome'] for o in obras],
                key="editar_obra"
            )
            
            obra = next(o for o in obras if o['nome'] == obra_nome)
            
            with st.form(key="form_editar_obra"):
                nome = st.text_input("Nome da Obra *", value=obra['nome'])
                local = st.text_input("Local/Endereço da Obra *", value=obra['local'])
                descricao = st.text_area("Descrição", value=obra['descricao'] or "")
                
                col1, col2 = st.columns(2)
                with col1:
                    cliente_nome = st.selectbox(
                        "Cliente *",
                        options=[c['nome'] for c in clientes],
                        index=[c['nome'] for c in clientes].index(obra.get('cliente_nome', clientes[0]['nome'])),
                        key="editar_select_cliente"
                    )
                
                with col2:
                    status = st.selectbox(
                        "Status",
                        options=["Planejamento", "Em Andamento", "Concluída", "Pausada"],
                        index=["Planejamento", "Em Andamento", "Concluída", "Pausada"].index(obra['status']),
                        key="editar_status_obra"
                    )
                
                col1, col2 = st.columns(2)
                with col1:
                    data_inicio = st.date_input(
                        "Data de Início *",
                        value=datetime.strptime(obra['data_inicio'], '%Y-%m-%d').date()
                    )
                with col2:
                    data_entrega = st.date_input(
                        "Data Prevista de Entrega *",
                        value=datetime.strptime(obra['data_prevista_entrega'], '%Y-%m-%d').date()
                    )
                
                observacoes = st.text_area("Observações Gerais", value=obra['observacoes'] or "")
                
                if st.form_submit_button("✅ Atualizar Obra"):
                    if not nome or not local or not cliente_nome:
                        st.error("Por favor, preencha os campos obrigatórios!")
                    elif data_entrega < data_inicio:
                        st.error("Data de entrega não pode ser anterior à data de início!")
                    else:
                        cliente_id = next(c['id'] for c in clientes if c['nome'] == cliente_nome)
                        
                        resultado = ObraService.atualizar_obra(
                            obra_id=obra['id'],
                            nome=nome.strip(),
                            local=local.strip(),
                            descricao=descricao.strip() if descricao else "",
                            cliente_id=cliente_id,
                            data_inicio=str(data_inicio),
                            data_prevista_entrega=str(data_entrega),
                            status=status,
                            observacoes=observacoes.strip() if observacoes else ""
                        )
                        
                        if resultado['sucesso']:
                            st.success(resultado['mensagem'])
                            st.rerun()
                        else:
                            st.error(f"Erro: {resultado['erro']}")
    
    # ============== ABA 4: CUSTOS ==============
    with aba4:
        st.subheader("Controle de Custos das Obras")
        
        obras = ObraService.listar_obras()
        
        if not obras:
            st.info("Nenhuma obra cadastrada.")
        else:
            # Adiciona dados de custos
            for obra in obras:
                custos = ObraService.obter_custos_obra(obra['id'])
                obra.update(custos)
            
            # Sumário de custos
            col1, col2, col3, col4 = st.columns(4)
            
            custo_previsto_total = sum(o['custo_previsto'] for o in obras)
            custo_real_total = sum(o['custo_real'] for o in obras)
            desvio_total = custo_real_total - custo_previsto_total
            desvio_pct = calcular_desvio_percentual(custo_previsto_total, custo_real_total)
            
            with col1:
                st.metric("Custo Previsto Total", formatar_moeda(custo_previsto_total))
            with col2:
                st.metric("Custo Real Total", formatar_moeda(custo_real_total))
            with col3:
                st.metric("Desvio Total", formatar_moeda(desvio_total))
            with col4:
                st.metric("Desvio %", f"{desvio_pct:.1f}%")
            
            st.markdown("---")
            
            # Tabela de custos por obra
            df_custos = pd.DataFrame([
                {
                    'Obra': o['nome'],
                    'Custo Previsto': formatar_moeda(o['custo_previsto']),
                    'Custo Real': formatar_moeda(o['custo_real']),
                    'Desvio': formatar_moeda(o['desvio']),
                    'Desvio %': f"{calcular_desvio_percentual(o['custo_previsto'], o['custo_real']):.1f}%"
                }
                for o in sorted(obras, key=lambda x: abs(x['desvio']), reverse=True)
            ])
            
            st.dataframe(df_custos, width='stretch', hide_index=True)


if __name__ == "__main__":
    renderizar_obras()
