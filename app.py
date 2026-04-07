"""
Aplicação Web de Gestão e Planejamento de Obras
Desenvolvida com Streamlit e SQLite

Uma solução completa para acompanhamento de obras de construção civil,
com foco em cadastro, planejamento, execução e dashboard gerencial.
"""

import streamlit as st
from pathlib import Path
import sys

# Adiciona o diretório ao path
sys.path.insert(0, str(Path(__file__).parent))

from database.init_db import init_database
from pages import dashboard, clientes, obras, etapas
from utils.helpers import inicializar_session_state


# ============== CONFIGURAÇÃO DA PÁGINA ==============
st.set_page_config(
    page_title="Gestão de Obras",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============== INICIALIZAÇÃO ==============
def main():
    """Função principal da aplicação."""
    
    # Inicializa o banco de dados
    init_database()
    
    # Inicializa variáveis de sessão
    inicializar_session_state()
    
    # ============== ESTILO PERSONALIZADO ==============
    st.markdown("""
        <style>
            /* Customização geral */
            .main {
                padding: 0rem 1rem;
            }
            
            /* Sidebar personalizada */
            .sidebar .sidebar-content {
                background-color: #f0f2f6;
            }
            
            /* Headers */
            h1 {
                color: #1f77b4;
                margin-bottom: 0.5rem;
            }
            
            h2 {
                color: #1f77b4;
            }
            
            /* Métrica */
            [data-testid="metric-container"] {
                background-color: #f0f2f6;
                padding: 1rem;
                border-radius: 0.5rem;
                border-left: 3px solid #1f77b4;
            }
            
            /* Tabs */
            .stTabs [data-baseweb="tab-list"] {
                gap: 2px;
                background: #f0f2f6;
                padding: 0.5rem;
                border-radius: 0.5rem;
            }
        </style>
    """, unsafe_allow_html=True)
    
    # ============== SIDEBAR ==============
    with st.sidebar:
        st.markdown("# 🏗️ Gestão de Obras")
        st.markdown("---")
        
        # Logo/Header
        st.markdown("""
            <div style="text-align: center; padding: 1rem;">
                <h3>Sistema de Gestão</h3>
                <p style="font-size: 0.9rem; color: #666;">
                    Planejamento e Execução de Obras
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Menu de navegação
        st.subheader("Menu de Navegação")
        
        paginas = {
            "📊 Dashboard": "dashboard",
            "👥 Clientes": "clientes",
            "🏗️ Obras": "obras",
            "🔧 Etapas": "etapas"
        }
        
        pagina = st.radio(
            "Escolha uma seção:",
            options=list(paginas.keys()),
            label_visibility="visible",
            index=0
        )
        
        pagina_selecionada = paginas[pagina]
        
        st.markdown("---")
        
        # Informações adicionais na sidebar
        st.subheader("ℹ️ Sobre")
        st.markdown("""
            **Versão:** 1.0.0
            
            **Desenvolvido com:**
            - Python + Streamlit
            - SQLite
            - Plotly
            
            **Funcionalidades:**
            - Cadastro de obras e clientes
            - Acompanhamento de etapas
            - Controle financeiro
            - Dashboard executivo
        """)
    
    # ============== CONTEÚDO PRINCIPAL ==============
    
    # Dashboard
    if pagina_selecionada == "dashboard":
        dashboard.renderizar_dashboard()
    
    # Clientes
    elif pagina_selecionada == "clientes":
        clientes.renderizar_clientes()
    
    # Obras
    elif pagina_selecionada == "obras":
        obras.renderizar_obras()
    
    # Etapas
    elif pagina_selecionada == "etapas":
        etapas.renderizar_etapas()
    
    # ============== FOOTER ==============
    st.markdown("---")
    st.markdown("""
        <div style="text-align: center; padding: 1rem; color: #666; font-size: 0.85rem;">
            <p>© 2024 - Sistema de Gestão de Obras | Desenvolvido com ❤️</p>
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
