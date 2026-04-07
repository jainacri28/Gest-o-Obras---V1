# Otimizações de Performance para Deploy

## 1. Cache de Dados
```python
@st.cache_data(ttl=3600)
def carregar_dados():
    # Adicionar esta decoração em todas as consultas ao DB
    pass
```

## 2. Lazy Loading
- Usar `st.tabs()` para dividir conteúdo
- Não carregar todos os gráficos simultaneamente

## 3. Compressão
```python
# requirements_prod.txt já inclui Gunicorn para produção
pip install -r requirements_prod.txt
```

## 4. Configuração do Streamlit
Criar arquivo `.streamlit/config.toml`:
```toml
[client]
showErrorDetails = false

[logger]
level = "warning"

[server]
maxUploadSize = 200
enableXsrfProtection = true
```

## 5. Variáveis de Ambiente
```bash
export STREAMLIT_SERVER_PORT=8501
export STREAMLIT_SERVER_HEADLESS=true
export STREAMLIT_LOGGER_LEVEL=warning
```

## 6. CI/CD - Script de Deploy
```bash
# install.sh
pip install -r requirements_prod.txt
streamlit run app.py --logger.level=warning --server.headless true --server.port 8501
```
