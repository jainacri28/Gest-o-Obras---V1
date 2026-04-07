"""
Script para inserir etapas das 10 obras no banco de dados.
Execute apenas uma vez: python inserir_etapas_obras.py
"""

from services.etapa_service import EtapaService

# Dados de etapas para as 10 obras
etapas_obras = [
    # Obra 1: Edifício Comercial Downtown
    {
        "obra_id": 1,
        "etapas": [
            {"tipo": "Construção Civil", "data_inicio": "2024-01-15", "data_final_prevista": "2024-08-15", "custo_previsto": 750000.00, "observacoes": "Estrutura do edifício"},
            {"tipo": "Hidráulica", "data_inicio": "2024-08-16", "data_final_prevista": "2024-11-15", "custo_previsto": 250000.00, "observacoes": "Sistema hidráulico completo"},
            {"tipo": "Elétrica", "data_inicio": "2024-11-16", "data_final_prevista": "2025-02-15", "custo_previsto": 300000.00, "observacoes": "Instalação elétrica"},
            {"tipo": "Acabamento", "data_inicio": "2025-02-16", "data_final_prevista": "2025-06-30", "custo_previsto": 200000.00, "observacoes": "Acabamento interior e exterior"},
        ]
    },
    # Obra 2: Residencial Horizonte Azul
    {
        "obra_id": 2,
        "etapas": [
            {"tipo": "Construção Civil", "data_inicio": "2024-02-01", "data_final_prevista": "2024-12-01", "custo_previsto": 1600000.00, "observacoes": "Estrutura dos blocos residenciais"},
            {"tipo": "Hidráulica", "data_inicio": "2024-12-02", "data_final_prevista": "2025-04-01", "custo_previsto": 400000.00, "observacoes": "Sistema de distribuição de água"},
            {"tipo": "Elétrica", "data_inicio": "2025-04-02", "data_final_prevista": "2025-08-01", "custo_previsto": 600000.00, "observacoes": "Rede elétrica residencial"},
            {"tipo": "Acabamento", "data_inicio": "2025-08-02", "data_final_prevista": "2025-12-20", "custo_previsto": 600000.00, "observacoes": "Acabamento de unidades"},
        ]
    },
    # Obra 3: Shopping Center Novo Oriente
    {
        "obra_id": 3,
        "etapas": [
            {"tipo": "Construção Civil", "data_inicio": "2024-03-10", "data_final_prevista": "2025-03-10", "custo_previsto": 2500000.00, "observacoes": "Estrutura metálica e alvenaria"},
            {"tipo": "Hidráulica", "data_inicio": "2025-03-11", "data_final_prevista": "2025-07-10", "custo_previsto": 750000.00, "observacoes": "Sistema sanitário e água"},
            {"tipo": "Elétrica", "data_inicio": "2025-07-11", "data_final_prevista": "2025-11-10", "custo_previsto": 1000000.00, "observacoes": "Instalação elétrica e iluminação"},
            {"tipo": "Acabamento", "data_inicio": "2025-11-11", "data_final_prevista": "2026-03-10", "custo_previsto": 750000.00, "observacoes": "Acabamento das lojas e áreas comuns"},
        ]
    },
    # Obra 4: Reforma Hotel Patrimônio
    {
        "obra_id": 4,
        "etapas": [
            {"tipo": "Construção Civil", "data_inicio": "2024-01-20", "data_final_prevista": "2024-05-20", "custo_previsto": 300000.00, "observacoes": "Demolição e preparação"},
            {"tipo": "Hidráulica", "data_inicio": "2024-05-21", "data_final_prevista": "2024-07-20", "custo_previsto": 150000.00, "observacoes": "Reforma do sistema hidráulico"},
            {"tipo": "Elétrica", "data_inicio": "2024-07-21", "data_final_prevista": "2024-09-20", "custo_previsto": 200000.00, "observacoes": "Atualização da rede elétrica"},
            {"tipo": "Acabamento", "data_inicio": "2024-09-21", "data_final_prevista": "2024-12-15", "custo_previsto": 150000.00, "observacoes": "Pintura, mobiliário e finalização"},
        ]
    },
    # Obra 5: Complexo Industrial Tecnológico
    {
        "obra_id": 5,
        "etapas": [
            {"tipo": "Construção Civil", "data_inicio": "2024-04-01", "data_final_prevista": "2025-04-01", "custo_previsto": 2300000.00, "observacoes": "Construção de galpões"},
            {"tipo": "Hidráulica", "data_inicio": "2025-04-02", "data_final_prevista": "2025-07-01", "custo_previsto": 550000.00, "observacoes": "Sistema de abastecimento industrial"},
            {"tipo": "Elétrica", "data_inicio": "2025-07-02", "data_final_prevista": "2025-09-30", "custo_previsto": 1050000.00, "observacoes": "Instalação de alta potência"},
            {"tipo": "Acabamento", "data_inicio": "2025-10-01", "data_final_prevista": "2025-09-30", "custo_previsto": 600000.00, "observacoes": "Acabamento dos espaços"},
        ]
    },
    # Obra 6: Condomínio Executive Residencial
    {
        "obra_id": 6,
        "etapas": [
            {"tipo": "Construção Civil", "data_inicio": "2024-05-15", "data_final_prevista": "2025-05-15", "custo_previsto": 1100000.00, "observacoes": "Construção do complexo"},
            {"tipo": "Hidráulica", "data_inicio": "2025-05-16", "data_final_prevista": "2025-08-15", "custo_previsto": 350000.00, "observacoes": "Sistemas de água e saneamento"},
            {"tipo": "Elétrica", "data_inicio": "2025-08-16", "data_final_prevista": "2025-11-15", "custo_previsto": 450000.00, "observacoes": "Rede elétrica"},
            {"tipo": "Acabamento", "data_inicio": "2025-11-16", "data_final_prevista": "2026-05-15", "custo_previsto": 300000.00, "observacoes": "Acabamento premium"},
        ]
    },
    # Obra 7: Escola Municipal Integrada
    {
        "obra_id": 7,
        "etapas": [
            {"tipo": "Construção Civil", "data_inicio": "2024-03-01", "data_final_prevista": "2024-11-01", "custo_previsto": 600000.00, "observacoes": "Construção da estrutura"},
            {"tipo": "Hidráulica", "data_inicio": "2024-11-02", "data_final_prevista": "2025-02-01", "custo_previsto": 200000.00, "observacoes": "Sistema hidráulico escolar"},
            {"tipo": "Elétrica", "data_inicio": "2025-02-02", "data_final_prevista": "2025-05-01", "custo_previsto": 250000.00, "observacoes": "Rede elétrica com segurança"},
            {"tipo": "Acabamento", "data_inicio": "2025-05-02", "data_final_prevista": "2025-08-30", "custo_previsto": 150000.00, "observacoes": "Acabamento seguro para crianças"},
        ]
    },
    # Obra 8: Hospital Estadual 24h
    {
        "obra_id": 8,
        "etapas": [
            {"tipo": "Construção Civil", "data_inicio": "2024-02-15", "data_final_prevista": "2025-02-15", "custo_previsto": 2900000.00, "observacoes": "Construção completa do hospital"},
            {"tipo": "Hidráulica", "data_inicio": "2025-02-16", "data_final_prevista": "2025-05-15", "custo_previsto": 900000.00, "observacoes": "Sistemas médicos de água"},
            {"tipo": "Elétrica", "data_inicio": "2025-05-16", "data_final_prevista": "2025-08-15", "custo_previsto": 1200000.00, "observacoes": "Rede elétrica hospitalar"},
            {"tipo": "Acabamento", "data_inicio": "2025-08-16", "data_final_prevista": "2026-06-30", "custo_previsto": 1000000.00, "observacoes": "Acabamento hospitalar e equipamentos"},
        ]
    },
    # Obra 9: Centro Comercial Premium Brasília
    {
        "obra_id": 9,
        "etapas": [
            {"tipo": "Construção Civil", "data_inicio": "2024-04-10", "data_final_prevista": "2024-12-10", "custo_previsto": 1000000.00, "observacoes": "Estrutura do prédio comercial"},
            {"tipo": "Hidráulica", "data_inicio": "2024-12-11", "data_final_prevista": "2025-03-10", "custo_previsto": 300000.00, "observacoes": "Sistemas hidráulicos"},
            {"tipo": "Elétrica", "data_inicio": "2025-03-11", "data_final_prevista": "2025-06-10", "custo_previsto": 400000.00, "observacoes": "Instalação elétrica premium"},
            {"tipo": "Acabamento", "data_inicio": "2025-06-11", "data_final_prevista": "2025-11-30", "custo_previsto": 300000.00, "observacoes": "Acabamento executivo"},
        ]
    },
    # Obra 10: Parque Aquático e Recreativo
    {
        "obra_id": 10,
        "etapas": [
            {"tipo": "Construção Civil", "data_inicio": "2024-05-01", "data_final_prevista": "2025-02-01", "custo_previsto": 800000.00, "observacoes": "Estrutura de piscinas e recreação"},
            {"tipo": "Hidráulica", "data_inicio": "2025-02-02", "data_final_prevista": "2025-05-01", "custo_previsto": 350000.00, "observacoes": "Sistemas de circulação de água"},
            {"tipo": "Elétrica", "data_inicio": "2025-05-02", "data_final_prevista": "2025-07-01", "custo_previsto": 250000.00, "observacoes": "Iluminação e segurança"},
            {"tipo": "Acabamento", "data_inicio": "2025-07-02", "data_final_prevista": "2025-10-20", "custo_previsto": 100000.00, "observacoes": "Acabamento e paisagismo"},
        ]
    },
]

def inserir_etapas():
    """Insere as etapas para todas as obras."""
    total_sucesso = 0
    total_falha = 0
    
    print("Iniciando inserção de etapas das obras...")
    print("=" * 80)
    
    for obra_data in etapas_obras:
        obra_id = obra_data["obra_id"]
        etapas = obra_data["etapas"]
        
        print(f"\n📋 Obra ID {obra_id}:")
        print("-" * 80)
        
        for etapa in etapas:
            resultado = EtapaService.criar_etapa(
                obra_id=obra_id,
                tipo=etapa["tipo"],
                data_inicio=etapa["data_inicio"],
                data_final_prevista=etapa["data_final_prevista"],
                custo_previsto=etapa["custo_previsto"],
                observacoes=etapa["observacoes"]
            )
            
            if resultado["sucesso"]:
                print(f"  ✓ {etapa['tipo']:<20} - ID: {resultado['id']:<3} | "
                      f"R$ {etapa['custo_previsto']:>12,.2f}")
                total_sucesso += 1
            else:
                print(f"  ✗ {etapa['tipo']:<20} - Erro: {resultado['erro']}")
                total_falha += 1
    
    print("\n" + "=" * 80)
    print(f"Inserção concluída!")
    print(f"✓ Total de etapas inseridas: {total_sucesso}")
    print(f"✗ Falhas: {total_falha}")
    print("=" * 80)

if __name__ == "__main__":
    inserir_etapas()
