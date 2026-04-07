"""
Script para inserir 10 obras de exemplo no banco de dados.
Execute apenas uma vez: python inserir_10_obras.py
"""

from services.obra_service import ObraService

# Lista de 10 obras com dados realistas
obras_dados = [
    {
        "nome": "Edifício Comercial Downtown",
        "local": "Centro - São Paulo, SP",
        "descricao": "Construção de edifício comercial com 15 andares",
        "cliente_id": 1,
        "data_inicio": "2024-01-15",
        "data_prevista_entrega": "2025-06-30",
        "status": "Em Andamento"
    },
    {
        "nome": "Residencial Horizonte Azul",
        "local": "Zona Leste - São Paulo, SP",
        "descricao": "Condomínio residencial com 200 unidades",
        "cliente_id": 2,
        "data_inicio": "2024-02-01",
        "data_prevista_entrega": "2025-12-20",
        "status": "Em Andamento"
    },
    {
        "nome": "Shopping Center Novo Oriente",
        "local": "Bairro Lapa - Rio de Janeiro, RJ",
        "descricao": "Shopping center com 120 lojas",
        "cliente_id": 3,
        "data_inicio": "2024-03-10",
        "data_prevista_entrega": "2026-03-10",
        "status": "Em Andamento"
    },
    {
        "nome": "Reforma Hotel Patrimônio",
        "local": "Bairro Savassi - Belo Horizonte, MG",
        "descricao": "Reforma completa de hotel 4 estrelas",
        "cliente_id": 4,
        "data_inicio": "2024-01-20",
        "data_prevista_entrega": "2024-12-15",
        "status": "Em Andamento"
    },
    {
        "nome": "Complexo Industrial Tecnológico",
        "local": "Parque Industrial - Curitiba, PR",
        "descricao": "Construção de galpões industriais com 50.000m²",
        "cliente_id": 5,
        "data_inicio": "2024-04-01",
        "data_prevista_entrega": "2025-09-30",
        "status": "Planejamento"
    },
    {
        "nome": "Condomínio Executive Residencial",
        "local": "Zona Norte - Porto Alegre, RS",
        "descricao": "Condomínio residencial premium com 80 apartamentos",
        "cliente_id": 6,
        "data_inicio": "2024-05-15",
        "data_prevista_entrega": "2026-05-15",
        "status": "Planejamento"
    },
    {
        "nome": "Escola Municipal Integrada",
        "local": "Bairro Centro - Fortaleza, CE",
        "descricao": "Construção de escola com capacidade para 1500 alunos",
        "cliente_id": 7,
        "data_inicio": "2024-03-01",
        "data_prevista_entrega": "2025-08-30",
        "status": "Em Andamento"
    },
    {
        "nome": "Hospital Estadual 24h",
        "local": "Região Centro-Sul - Salvador, BA",
        "descricao": "Hospital com 400 leitos e centro cirúrgico",
        "cliente_id": 8,
        "data_inicio": "2024-02-15",
        "data_prevista_entrega": "2026-06-30",
        "status": "Em Andamento"
    },
    {
        "nome": "Centro Comercial Premium Brasília",
        "local": "Asa Sul - Brasília, DF",
        "descricao": "Centro comercial com escritórios e salas comerciais",
        "cliente_id": 9,
        "data_inicio": "2024-04-10",
        "data_prevista_entrega": "2025-11-30",
        "status": "Em Andamento"
    },
    {
        "nome": "Parque Aquático e Recreativo",
        "local": "Bairro Lagoa - Florianópolis, SC",
        "descricao": "Parque aquático com área coberta e piscinas",
        "cliente_id": 10,
        "data_inicio": "2024-05-01",
        "data_prevista_entrega": "2025-10-20",
        "status": "Planejamento"
    },
]

def inserir_obras():
    """Insere 10 obras no banco de dados."""
    sucesso = 0
    falha = 0
    
    print("Iniciando inserção de 10 obras...")
    print("-" * 70)
    
    for i, obra in enumerate(obras_dados, 1):
        resultado = ObraService.criar_obra(
            nome=obra["nome"],
            local=obra["local"],
            descricao=obra["descricao"],
            cliente_id=obra["cliente_id"],
            data_inicio=obra["data_inicio"],
            data_prevista_entrega=obra["data_prevista_entrega"],
            status=obra["status"],
            observacoes=""
        )
        
        if resultado["sucesso"]:
            print(f"✓ [{i}/10] {obra['nome']} - ID: {resultado['id']}")
            sucesso += 1
        else:
            print(f"✗ [{i}/10] {obra['nome']} - Erro: {resultado['erro']}")
            falha += 1
    
    print("-" * 70)
    print(f"Inserção concluída!")
    print(f"✓ Sucesso: {sucesso}")
    print(f"✗ Falhas: {falha}")
    print("-" * 70)

if __name__ == "__main__":
    inserir_obras()
