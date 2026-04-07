# 🏗️ Sistema de Gestão de Obras

Uma aplicação web completa desenvolvida em Python com Streamlit e SQLite para gestão e planejamento de obras de construção civil.

## 📋 Funcionalidades

### 1. **Dashboard Gerencial** 📊
- Indicadores principais (total de obras, obras em andamento, concluídas)
- Visualização de custos previstos vs. reais
- Gráficos de progresso das obras
- Ranking de desvio de custo
- Análise por tipo de etapa
- Tabela detalhada de todas as obras

### 2. **Cadastro de Clientes** 👥
- Criar, editar e deletar clientes
- Registrar: nome, CPF/CNPJ, telefone, e-mail, endereço
- Lista completa com filtros
- Validação de dados únicos

### 3. **Gerenciamento de Obras** 🏗️
- Cadastro completo de obras
- Campos: nome, local, descrição, cliente, datas, status
- Acompanhamento de progresso
- Cálculo automático de custos
- Filtros por cliente e status
- Controle financeiro integrado

### 4. **Acompanhamento de Etapas** 🔧
- 4 tipos de etapas: Construção Civil, Hidráulica, Elétrica, Acabamento
- Registrar progresso percentual
- Acompanhamento de datas (início, previsão, realizado)
- Custos por etapa (previsto e real)
- Status da etapa (Não Iniciada, Em Andamento, Concluída, Pausada)
- Observações detalhadas

### 5. **Controle Financeiro** 💰
- Custo previsto vs. custo real por obra
- Cálculo automático de desvios
- Percentual de desvio
- Análise por etapa
- Relatório consolidado

### 6. **Banco de Dados SQLite** 🗄️
Estrutura otimizada com tabelas:
- `clientes`: Informações dos clientes
- `obras`: Dados das obras
- `etapas_obra`: Etapas e progresso
- `custos`: Lançamentos financeiros

## 🚀 Como Iniciar

### Pré-requisitos
- Python 3.8+
- pip (gerenciador de pacotes Python)

### Instalação

1. **Clone ou baixe o projeto:**
```bash
cd "Gestão de Obras"
```

2. **Crie um ambiente virtual (recomendado):**
```bash
python -m venv venv
```

3. **Ative o ambiente virtual:**
   - **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   - **Linux/Mac:**
   ```bash
   source venv/bin/activate
   ```

4. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

### Executação

```bash
streamlit run app.py
```

A aplicação abrirá automaticamente no navegador padrão no endereço `http://localhost:8501`

## 📁 Estrutura do Projeto

```
Gestão de Obras/
├── app.py                      # Arquivo principal da aplicação
├── requirements.txt            # Dependências Python
├── README.md                   # Este arquivo
├── obras.db                    # Banco de dados SQLite (criado automaticamente)
│
├── database/
│   ├── __init__.py
│   └── init_db.py             # Inicialização e criação das tabelas
│
├── services/
│   ├── __init__.py
│   ├── cliente_service.py      # Operações CRUD de clientes
│   ├── obra_service.py         # Operações CRUD de obras
│   └── etapa_service.py        # Operações CRUD de etapas
│
├── pages/
│   ├── __init__.py
│   ├── dashboard.py            # Página do dashboard
│   ├── clientes.py             # Página de clientes
│   ├── obras.py                # Página de obras
│   └── etapas.py               # Página de etapas
│
└── utils/
    ├── __init__.py
    └── helpers.py              # Funções utilitárias
```

## 🎯 Guia de Uso

### Menu Inicial - Dashboard
1. Visualize todos os indicadores principais
2. Analise gráficos de progresso e custos
3. Identifique obras com maior desvio de custo
4. Acompanhe o percentual médio de avanço

### Gerenciando Clientes
1. Acesse a seção "Clientes" no menu lateral
2. **Listar:** Veja todos os clientes cadastrados
3. **Novo:** Cadastre um novo cliente com seus dados
4. **Editar:** Selecione e edite informações de um cliente
5. **Deletar:** Remova um cliente (apenas se sem obras associadas)

### Criando e Gerenciando Obras
1. Acesse a seção "Obras"
2. **Novo:** 
   - Selecione um cliente
   - Preencha dados da obra (nome, local, descrição)
   - Defina datas (início e previsão de entrega)
   - Cadastre
3. **Editar:** Altere dados da obra conforme necessário
4. **Custos:** Visualize análise financeira consolidada

### Acompanhando Etapas
1. Acesse a seção "Etapas"
2. Selecione uma obra
3. **Acompanhamento:** Veja resumo e detalhes
4. **Nova Etapa:** 
   - Escolha o tipo (Construção, Hidráulica, Elétrica, Acabamento)
   - Preencha datas e custos
   - Defina o progresso inicial
5. **Editar:** Atualize progresso, datas reais e custos
6. **Análise de Custos:** Veja resumo financeiro por etapa

## 📊 Indicadores e Métricas

O sistema calcula automaticamente:

- **Custo Previsto Total:** Soma de todos os custos previstos
- **Custo Real Total:** Soma de todos os custos reais
- **Desvio:** Diferença entre real e previsto
- **Percentual de Desvio:** (Real - Previsto) / Previsto × 100
- **Progresso Médio:** Média do percentual de conclusão de todas as etapas
- **Taxa de Conclusão por Etapa:** Percentual de etapas concluídas vs. total

## 🛠️ Tecnologias Utilizadas

- **Streamlit:** Framework web interativo para Python
- **SQLite:** Banco de dados relacional leve
- **Pandas:** Manipulação e análise de dados
- **Plotly:** Gráficos interativos e modernos
- **Python 3.8+:** Linguagem de programação

## ⚙️ Recursos Avançados

- ✅ Validação automática de dados
- ✅ Cálculos financeiros em tempo real
- ✅ Interface responsiva e moderna
- ✅ Navegação intuitiva via sidebar
- ✅ Múltiplos filtros para análise
- ✅ Tratamento robusto de erros
- ✅ Banco de dados auto-inicializável

## 📝 Observações

- O banco de dados SQLite é criado automaticamente na primeira execução
- Todos os dados são armazenados localmente
- A aplicação não requer configuração externa

## 🔒 Segurança

- Validação de entrada de dados
- Prevenção de erros SQL via prepared statements
- Controle de constraint de integridade referencial

## 🚦 Status

**Versão:** 1.0.0  
**Status:** ✅ Pronto para Produção

## 📧 Suporte

Para dúvidas ou problemas:
- Verifique se todas as dependências foram instaladas
- Confirme que está usando Python 3.8 ou superior
- Limpe o cache do navegador se houver problemas de exibição

## 📄 Licença

Projeto de gestão de obras - Livre para uso pessoal e comercial.

---

**Desenvolvido com ❤️ usando Streamlit e Python**
