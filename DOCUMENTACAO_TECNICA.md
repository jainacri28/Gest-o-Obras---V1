# 📖 Documentação Técnica - API de Serviços

## Visão Geral

O sistema é estruturado em camadas de serviço que implementam operações CRUD para cada entidade do sistema.

## 🔧 Serviços Disponíveis

### 1. ClienteService
Gerencia operações com clientes.

#### Métodos

**criar_cliente(nome, cpf_cnpj, telefone, email, endereco)**
- Cria um novo cliente
- Retorna: `dict` com `sucesso`, `id`, `mensagem` ou `erro`
- Validação: Nome e CPF/CNPJ únicos obrigatórios

**obter_cliente(cliente_id)**
- Obtém dados de um cliente específico
- Retorna: `dict` com os dados ou `None`

**listar_clientes()**
- Lista todos os clientes cadastrados
- Retorna: `list` de dicionários

**atualizar_cliente(cliente_id, nome, cpf_cnpj, telefone, email, endereco)**
- Atualiza dados de um cliente
- Retorna: `dict` com resultado e mensagem

**deletar_cliente(cliente_id)**
- Deleta um cliente (apenas se sem obras)
- Retorna: `dict` com resultado e mensagem

**obter_total_clientes()**
- Retorna o total de clientes cadastrados
- Retorna: `int`

---

### 2. ObraService
Gerencia operações com obras.

#### Métodos

**criar_obra(nome, local, descricao, cliente_id, data_inicio, data_prevista_entrega, status, observacoes)**
- Cria uma nova obra
- Retorna: `dict` com `sucesso`, `id`, `mensagem` ou `erro`

**obter_obra(obra_id)**
- Obtém dados de uma obra com informações do cliente
- Retorna: `dict` com os dados ou `None`

**listar_obras(cliente_id=None, status=None)**
- Lista obras com filtros opcionais
- Parâmetros:
  - `cliente_id` (int, opcional): Filtrar por cliente
  - `status` (str, opcional): Filtrar por status
- Retorna: `list` de dicionários

**atualizar_obra(obra_id, nome, local, descricao, cliente_id, data_inicio, data_prevista_entrega, status, observacoes)**
- Atualiza dados de uma obra
- Retorna: `dict` com resultado

**deletar_obra(obra_id)**
- Deleta uma obra e todas as etapas/custos associados
- Retorna: `dict` com resultado

**obter_total_obras()**
- Retorna total de obras cadastradas
- Retorna: `int`

**obter_obras_por_status(status)**
- Retorna total de obras com um status específico
- Parâmetros:
  - `status` (str): Status da obra
- Retorna: `int`

**obter_custos_obra(obra_id)**
- Calcula custos de uma obra
- Retorna: `dict` com:
  - `custo_previsto`: float
  - `custo_real`: float
  - `desvio`: float
  - `percentual_desvio`: float

**obter_progresso_obra(obra_id)**
- Calcula progresso médio eine acromealetapa
- Retorna: `float` (0-100)

---

### 3. EtapaService
Gerencia operações com etapas da obra.

#### Constantes

```python
TIPOS_ETAPA = ["Construção Civil", "Hidráulica", "Elétrica", "Acabamento"]
STATUS_ETAPA = ["Não Iniciada", "Em Andamento", "Concluída", "Pausada"]
```

#### Métodos

**criar_etapa(obra_id, tipo, data_inicio, data_final_prevista, custo_previsto, observacoes)**
- Cria uma nova etapa
- Retorna: `dict` com `sucesso`, `id`, `mensagem` ou `erro`

**obter_etapa(etapa_id)**
- Obtém dados de uma etapa
- Retorna: `dict` ou `None`

**listar_etapas_obra(obra_id)**
- Lista etapas de uma obra
- Retorna: `list` de dicionários

**atualizar_etapa(etapa_id, tipo, percentual_concluido, data_inicio, data_final_prevista, data_final_real, custo_previsto, custo_real, status, observacoes)**
- Atualiza uma etapa
- Retorna: `dict` com resultado

**deletar_etapa(etapa_id)**
- Deleta uma etapa
- Retorna: `dict` com resultado

**adicionar_custo(obra_id, etapa_id, descricao, valor, tipo, data_lancamento, observacoes)**
- Adiciona um custo/lançamento financeiro
- Parâmetros:
  - `tipo` (str): "Previsto" ou "Real"
- Retorna: `dict` com resultado

**listar_custos_obra(obra_id)**
- Lista todos os custos de uma obra
- Retorna: `list` de dicionários

**obter_resumo_etapas(obra_id)**
- Obtém resumo consolidado das etapas
- Retorna: `dict` com:
  - `total_etapas`: int
  - `etapas_concluidas`: int
  - `etapas_andamento`: int
  - `percentual_medio`: float
  - `custo_previsto_total`: float
  - `custo_real_total`: float

---

## 🛠️ Funções Auxiliares (helpers.py)

### Formatação

**formatar_moeda(valor)**
- Formata valor em moeda brasileira
- Retorna: `str` "R$ X.XXX,XX"

**formatar_percentual(valor)**
- Formata valor como percentual
- Retorna: `str` "XX,X%"

### Cores e Emojis

**obter_cor_status(status)**
- Retorna cor HTML baseada no status
- Retorna: `str` (código hex)

**obter_emoji_status(status)**
- Retorna emoji apropriado para status
- Retorna: `str`

### Cálculos

**calcular_desvio_percentual(valor_previsto, valor_real)**
- Calcula % de desvio
- Retorna: `float`

**obter_indicador_desvio(desvio_percentual)**
- Retorna indicador visual do desvio
- Retorna: `tuple` (cor, emoji, texto)

### DataFrames

**gerar_dataframe_obras(obras_com_custos)**
- Cria DataFrame formatado de obras
- Retorna: `pd.DataFrame`

**exportar_para_csv(df, nome_arquivo)**
- Prepara DataFrame para export
- Retorna: `str` (CSV)

---

## 📦 Banco de Dados

### Tabela: clientes
- `id` (INTEGER PRIMARY KEY)
- `nome` (TEXT UNIQUE NOT NULL)
- `cpf_cnpj` (TEXT UNIQUE NOT NULL)
- `telefone` (TEXT)
- `email` (TEXT)
- `endereco` (TEXT)
- `data_criacao` (TIMESTAMP)
- `data_atualizacao` (TIMESTAMP)

### Tabela: obras
- `id` (INTEGER PRIMARY KEY)
- `nome` (TEXT NOT NULL)
- `local` (TEXT NOT NULL)
- `descricao` (TEXT)
- `cliente_id` (INTEGER FOREIGN KEY)
- `data_inicio` (DATE NOT NULL)
- `data_prevista_entrega` (DATE NOT NULL)
- `status` (TEXT NOT NULL DEFAULT 'Planejamento')
- `observacoes` (TEXT)
- `data_criacao` (TIMESTAMP)
- `data_atualizacao` (TIMESTAMP)

### Tabela: etapas_obra
- `id` (INTEGER PRIMARY KEY)
- `obra_id` (INTEGER FOREIGN KEY)
- `tipo` (TEXT NOT NULL)
- `percentual_concluido` (REAL DEFAULT 0)
- `data_inicio` (DATE)
- `data_final_prevista` (DATE)
- `data_final_real` (DATE)
- `custo_previsto` (REAL DEFAULT 0)
- `custo_real` (REAL DEFAULT 0)
- `status` (TEXT NOT NULL DEFAULT 'Não Iniciada')
- `observacoes` (TEXT)
- `data_criacao` (TIMESTAMP)
- `data_atualizacao` (TIMESTAMP)

### Tabela: custos
- `id` (INTEGER PRIMARY KEY)
- `obra_id` (INTEGER FOREIGN KEY)
- `etapa_id` (INTEGER FOREIGN KEY)
- `descricao` (TEXT NOT NULL)
- `valor` (REAL NOT NULL)
- `tipo` (TEXT NOT NULL)
- `data_lancamento` (DATE NOT NULL)
- `observacoes` (TEXT)
- `data_criacao` (TIMESTAMP)

---

## 💡 Exemplos de Uso

### Criar um cliente
```python
from services.cliente_service import ClienteService

resultado = ClienteService.criar_cliente(
    nome="João Silva",
    cpf_cnpj="123.456.789-00",
    telefone="(11) 98765-4321",
    email="joao@example.com",
    endereco="Rua X, nº 100, São Paulo"
)

if resultado['sucesso']:
    cliente_id = resultado['id']
    print(f"Cliente criado com ID: {cliente_id}")
else:
    print(f"Erro: {resultado['erro']}")
```

### Criar uma obra
```python
from services.obra_service import ObraService

resultado = ObraService.criar_obra(
    nome="Prédio Comercial",
    local="Centro - São Paulo",
    descricao="Construção de prédio comercial",
    cliente_id=1,
    data_inicio="2024-01-15",
    data_prevista_entrega="2024-12-31",
    status="Em Andamento"
)
```

### Obter custos de uma obra
```python
custos = ObraService.obter_custos_obra(obra_id=1)
print(f"Previsto: R$ {custos['custo_previsto']:.2f}")
print(f"Real: R$ {custos['custo_real']:.2f}")
print(f"Desvio: {custos['percentual_desvio']:.1f}%")
```

### Listar etapas de uma obra
```python
from services.etapa_service import EtapaService

etapas = EtapaService.listar_etapas_obra(obra_id=1)
for etapa in etapas:
    print(f"{etapa['tipo']}: {etapa['percentual_concluido']}% - {etapa['status']}")
```

---

## 🔐 Tratamento de Erros

Todos os serviços implementam validações e tratamento de erros:
- Campos obrigatórios validados
- Integridade referencial mantida
- Valores únicos garantidos via constraints
- Exceções capturadas e reportadas como mensagens amigáveis

---

## 📝 Versionamento

- **v1.0.0:** Release inicial com funcionalidades completas

---

**Última atualização:** Março 2024
