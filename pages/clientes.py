"""
Página de Gerenciamento de Clientes.
Permite CRUD de clientes.
"""

import streamlit as st
import pandas as pd
from services.cliente_service import ClienteService


def renderizar_clientes():
    """Renderiza a página de gerenciamento de clientes."""
    
    st.set_page_config(page_title="Clientes", layout="wide")
    st.title("👥 Gerenciamento de Clientes")
    st.markdown("---")
    
    # Abas para organizar funcionalidades
    aba1, aba2, aba3 = st.tabs(["📋 Listar Clientes", "➕ Novo Cliente", "✏️ Editar Cliente"])
    
    # ============== ABA 1: LISTAR CLIENTES ==============
    with aba1:
        st.subheader("Lista de Clientes")
        
        clientes = ClienteService.listar_clientes()
        
        if not clientes:
            st.info("Nenhum cliente cadastrado ainda.")
        else:
            # Exibe métrica
            st.metric("Total de Clientes", len(clientes))
            
            # Cria DataFrame para exibição
            df = pd.DataFrame([
                {
                    'ID': c['id'],
                    'Nome': c['nome'],
                    'CPF/CNPJ': c['cpf_cnpj'],
                    'Telefone': c['telefone'] or 'N/A',
                    'E-mail': c['email'] or 'N/A',
                    'Endereço': c['endereco'] or 'N/A'
                }
                for c in clientes
            ])
            
            st.dataframe(df, width='stretch', hide_index=True)
            
            # Opção de deletar cliente
            st.markdown("---")
            st.subheader("🗑️ Deletar Cliente")
            
            cliente_selecionado = st.selectbox(
                "Selecione um cliente para deletar:",
                options=[c['nome'] for c in clientes],
                key="deletar_cliente"
            )
            
            if st.button("🗑️ Deletar Cliente", key="btn_deletar_cliente"):
                cliente_id = next(c['id'] for c in clientes if c['nome'] == cliente_selecionado)
                resultado = ClienteService.deletar_cliente(cliente_id)
                
                if resultado['sucesso']:
                    st.success(resultado['mensagem'])
                    st.rerun()
                else:
                    st.error(resultado['erro'])
    
    # ============== ABA 2: NOVO CLIENTE ==============
    with aba2:
        st.subheader("Cadastrar Novo Cliente")
        
        with st.form(key="form_novo_cliente"):
            nome = st.text_input("Nome *", placeholder="Ex: João da Silva")
            
            col1, col2 = st.columns(2)
            with col1:
                cpf_cnpj = st.text_input("CPF/CNPJ *", placeholder="Ex: 123.456.789-00")
            with col2:
                telefone = st.text_input("Telefone", placeholder="Ex: (11) 98765-4321")
            
            email = st.text_input("E-mail", placeholder="Ex: joao@example.com")
            endereco = st.text_area("Endereço", placeholder="Ex: Rua X, nº 123, São Paulo - SP")
            
            st.markdown("**Campos obrigatórios marcados com * ")
            
            if st.form_submit_button("✅ Cadastrar Cliente"):
                # Validações
                if not nome or not cpf_cnpj:
                    st.error("Por favor, preencha os campos obrigatórios!")
                else:
                    resultado = ClienteService.criar_cliente(
                        nome=nome.strip(),
                        cpf_cnpj=cpf_cnpj.strip(),
                        telefone=telefone.strip() if telefone else None,
                        email=email.strip() if email else None,
                        endereco=endereco.strip() if endereco else None
                    )
                    
                    if resultado['sucesso']:
                        st.success(f"{resultado['mensagem']}")
                        st.balloons()
                    else:
                        st.error(f"Erro: {resultado['erro']}")
    
    # ============== ABA 3: EDITAR CLIENTE ==============
    with aba3:
        st.subheader("Editar Cliente")
        
        clientes = ClienteService.listar_clientes()
        
        if not clientes:
            st.info("Nenhum cliente cadastrado para editar.")
        else:
            cliente_nome = st.selectbox(
                "Selecione um cliente para editar:",
                options=[c['nome'] for c in clientes],
                key="editar_cliente"
            )
            
            cliente = next(c for c in clientes if c['nome'] == cliente_nome)
            
            with st.form(key="form_editar_cliente"):
                nome = st.text_input("Nome *", value=cliente['nome'])
                
                col1, col2 = st.columns(2)
                with col1:
                    cpf_cnpj = st.text_input("CPF/CNPJ *", value=cliente['cpf_cnpj'])
                with col2:
                    telefone = st.text_input("Telefone", value=cliente['telefone'] or "")
                
                email = st.text_input("E-mail", value=cliente['email'] or "")
                endereco = st.text_area("Endereço", value=cliente['endereco'] or "")
                
                if st.form_submit_button("✅ Atualizar Cliente"):
                    if not nome or not cpf_cnpj:
                        st.error("Por favor, preencha os campos obrigatórios!")
                    else:
                        resultado = ClienteService.atualizar_cliente(
                            cliente_id=cliente['id'],
                            nome=nome.strip(),
                            cpf_cnpj=cpf_cnpj.strip(),
                            telefone=telefone.strip() if telefone else None,
                            email=email.strip() if email else None,
                            endereco=endereco.strip() if endereco else None
                        )
                        
                        if resultado['sucesso']:
                            st.success(resultado['mensagem'])
                            st.rerun()
                        else:
                            st.error(f"Erro: {resultado['erro']}")


if __name__ == "__main__":
    renderizar_clientes()
