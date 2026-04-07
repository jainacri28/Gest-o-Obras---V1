# 🚀 Guia Rápido - Início em 5 Minutos

## 1️⃣ Instalação Rápida

### Windows
```bash
# Abra o terminal (PowerShell ou Cmd)

# Navegue para a pasta do projeto
cd "Gestão de Obras"

# Execute o script
run_app.bat
```

### Linux / Mac
```bash
# Abra o terminal
cd "Gestão de Obras"

# Crie ambiente virtual
python3 -m venv venv
source venv/bin/activate  # Mac/Linux

# Instale dependências
pip install -r requirements.txt

# Execute a aplicação
streamlit run app.py
```

## 2️⃣ Primeira Execução

A aplicação abrirá automaticamente no navegador em `http://localhost:8501`

## 3️⃣ Carregar Dados de Exemplo (Opcional)

Quer testar com dados?

```bash
python criar_dados_exemplo.py
```

Isso criará:
- ✅ 3 clientes de exemplo
- ✅ 3 obras de exemplo  
- ✅ 9 etapas de exemplo (com custos realistas)
- ✅ Dados prontos para análise no dashboard

## 4️⃣ Fluxo Recomendado

### Primeira Vez
1. **Dashboard** → Veja a tela inicial (vazia inicialmente)
2. **Clientes** → Crie pelo menos 1 cliente
3. **Obras** → Crie uma obra e associe ao cliente
4. **Etapas** → Adicione etapas à obra
5. **Dashboard** → Analytics e gráficos aparecem!

### Uso Diário
1. **Dashboard** → Acompanhamento executivo
2. **Obras** → Atualizar status e progresso
3. **Etapas** → Registrar avanço e custos reais
4. **Dashboard** → Gerar insights

## 5️⃣ Dúvidas Rápidas

**P: Perdeu a conexão?**  
R: Atualize a página do navegador. O servidor continua rodando.

**P: Quer parar a aplicação?**  
R: Pressione `Ctrl+C` no terminal.

**P: Como resetar os dados?**  
R: Delete o arquivo `obras.db` e reinicie.

**P: Onde estão meus dados?**  
R: No arquivo `obras.db` na pasta principal (é um arquivo SQLite local).

## 6️⃣ Estrutura do Menu

```
📊 Dashboard
├─ Indicadores principais
├─ Gráficos de análise
├─ Ranking de desvios
└─ Tabela detalhada

👥 Clientes
├─ Listar clientes
├─ Novo cliente
├─ Editar cliente
└─ Deletar cliente

🏗️ Obras
├─ Listar obras
├─ Nova obra
├─ Editar obra
└─ Controle financeiro

🔧 Etapas
├─ Acompanhamento
├─ Nova etapa
├─ Editar etapa
└─ Análise de custos
```

## 🎯 Casos de Uso Comuns

### Criar uma Obra do Zero
1. **Clientes** → ➕ Novo Cliente → Preencha dados → Cadastrar
2. **Obras** → ➕ Nova Obra → Selecione cliente → Preencha dados
3. **Etapas** → ➕ Nova Etapa (4 tipos) → Configure custos
4. **Dashboard** → Visualize análises!

### Acompanhar Progresso Semanal
1. **Obras** → Veja lista e status
2. **Etapas** → Selecione obra → Edite progresso (%)
3. **Etapas** → Atualize custos reais
4. **Dashboard** → Verifique desvios

### Analisar Financeiro por Obra
1. **Obras** → Aba "💰 Custos"
2. Veja todos os custos previstos vs. reais
3. Identifique obras com desvio

## 📊 Você Consegue Fazer

✅ Cadastrar ilimitados clientes e obras  
✅ Rastrear 4 tipos de etapas (Civil, Hidráulica, Elétrica, Acabamento)  
✅ Registrar custos previstos E custos reais  
✅ Calcular automaticamente desvios  
✅ Visualizar gráficos em tempo real  
✅ Filtrar dados por cliente e status  
✅ Acompanhar progresso percentual  
✅ Exportar dados (salve como CSV)  
✅ Dashboard executivo profissional  

## 📞 Precisa de Ajuda?

Consulte:
- `README.md` → Documentação completa
- `DOCUMENTACAO_TECNICA.md` → Detalhes técnicos
- Este arquivo → Perguntas rápidas

---

**Pronto para começar? Abra o app agora!** 🎉
