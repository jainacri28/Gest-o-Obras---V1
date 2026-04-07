"""
Script para popular o banco de dados com dados de exemplo.
Útil para testes e demonstração do sistema.
"""

from database.init_db import init_database, get_connection
from services.cliente_service import ClienteService
from services.obra_service import ObraService
from services.etapa_service import EtapaService
from datetime import datetime, timedelta


def criar_dados_exemplo():
    """Cria dados de exemplo no banco de dados."""
    
    print("=" * 60)
    print("  Populando banco com dados de exemplo")
    print("=" * 60)
    
    # Inicializa o banco
    init_database()
    print("✓ Banco de dados inicializado")
    
    # ============== CLIENTES ==============
    print("\n[1] Criando clientes de exemplo...")
    
    clientes_exemplo = [
        {
            "nome": "Empresa Construção Ltda",
            "cpf_cnpj": "12.345.678/0001-99",
            "telefone": "(11) 3000-0000",
            "email": "contato@construcao.com.br",
            "endereco": "Avenida Paulista, 1000, São Paulo - SP"
        },
        {
            "nome": "Imobiliária Moderna S.A.",
            "cpf_cnpj": "98.765.432/0001-11",
            "telefone": "(21) 2000-0000",
            "email": "info@imobiliaria.com.br",
            "endereco": "Rua das Flores, 500, Rio de Janeiro - RJ"
        },
        {
            "nome": "João Carlos Silva",
            "cpf_cnpj": "123.456.789-00",
            "telefone": "(85) 98765-4321",
            "email": "joao@example.com",
            "endereco": "Rua Principal, 100, Fortaleza - CE"
        }
    ]
    
    cliente_ids = []
    for cliente in clientes_exemplo:
        resultado = ClienteService.criar_cliente(**cliente)
        if resultado['sucesso']:
            cliente_ids.append(resultado['id'])
            print(f"  ✓ {cliente['nome']}")
        else:
            print(f"  ✗ {cliente['nome']}: {resultado['erro']}")
    
    if not cliente_ids:
        print("Erro: Nenhum cliente foi criado!")
        return
    
    # ============== OBRAS ==============
    print("\n[2] Criando obras de exemplo...")
    
    obras_exemplo = [
        {
            "nome": "Edifício Comercial Centro",
            "local": "Avenida Paulista, 1000 - São Paulo",
            "descricao": "Prédio comercial com 15 andares",
            "cliente_id": cliente_ids[0],
            "data_inicio": "2024-01-15",
            "data_prevista_entrega": "2024-12-31",
            "status": "Em Andamento"
        },
        {
            "nome": "Residencial Lux",
            "local": "Bairro Ipanema - Rio de Janeiro",
            "descricao": "Conjunto residencial com 100 apartamentos",
            "cliente_id": cliente_ids[1],
            "data_inicio": "2024-03-01",
            "data_prevista_entrega": "2025-06-30",
            "status": "Em Andamento"
        },
        {
            "nome": "Shopping Center Fortaleza",
            "local": "Centro - Fortaleza",
            "descricao": "Centro comercial com lojas e cinema",
            "cliente_id": cliente_ids[2],
            "data_inicio": "2023-06-01",
            "data_prevista_entrega": "2024-06-30",
            "status": "Concluída"
        }
    ]
    
    obra_ids = []
    for obra in obras_exemplo:
        resultado = ObraService.criar_obra(**obra)
        if resultado['sucesso']:
            obra_ids.append(resultado['id'])
            print(f"  ✓ {obra['nome']}")
        else:
            print(f"  ✗ {obra['nome']}: {resultado['erro']}")
    
    if not obra_ids:
        print("Erro: Nenhuma obra foi criada!")
        return
    
    # ============== ETAPAS ==============
    print("\n[3] Criando etapas de exemplo...")
    
    etapas_exemplo = [
        # Obra 1
        {
            "obra_id": obra_ids[0],
            "tipo": "Construção Civil",
            "data_inicio": "2024-01-15",
            "data_final_prevista": "2024-06-30",
            "custo_previsto": 150000.00,
            "observacoes": "Fundações e estrutura"
        },
        {
            "obra_id": obra_ids[0],
            "tipo": "Hidráulica",
            "data_inicio": "2024-07-01",
            "data_final_prevista": "2024-09-30",
            "custo_previsto": 45000.00,
            "observacoes": "Instalações hidráulicas"
        },
        {
            "obra_id": obra_ids[0],
            "tipo": "Elétrica",
            "data_inicio": "2024-08-01",
            "data_final_prevista": "2024-10-15",
            "custo_previsto": 60000.00,
            "observacoes": "Instalações elétricas e painéis"
        },
        {
            "obra_id": obra_ids[0],
            "tipo": "Acabamento",
            "data_inicio": "2024-10-16",
            "data_final_prevista": "2024-12-31",
            "custo_previsto": 80000.00,
            "observacoes": "Acabamentos, pintura e limpeza"
        },
        # Obra 2
        {
            "obra_id": obra_ids[1],
            "tipo": "Construção Civil",
            "data_inicio": "2024-03-01",
            "data_final_prevista": "2024-12-31",
            "custo_previsto": 200000.00,
            "observacoes": "Estrutura dos 8 blocos"
        },
        {
            "obra_id": obra_ids[1],
            "tipo": "Hidráulica",
            "data_inicio": "2024-09-01",
            "data_final_prevista": "2025-03-31",
            "custo_previsto": 80000.00,
            "observacoes": "Redes de água e esgoto"
        },
        # Obra 3
        {
            "obra_id": obra_ids[2],
            "tipo": "Construção Civil",
            "data_inicio": "2023-06-01",
            "data_final_prevista": "2024-02-28",
            "custo_previsto": 300000.00,
            "observacoes": "Estrutura principal - CONCLUÍDA"
        },
        {
            "obra_id": obra_ids[2],
            "tipo": "Hidráulica",
            "data_inicio": "2023-09-01",
            "data_final_prevista": "2024-04-30",
            "custo_previsto": 120000.00,
            "observacoes": "Instalações - CONCLUÍDA"
        },
        {
            "obra_id": obra_ids[2],
            "tipo": "Acabamento",
            "data_inicio": "2024-02-01",
            "data_final_prevista": "2024-06-30",
            "custo_previsto": 150000.00,
            "observacoes": "Acabamentos - CONCLUÍDA"
        }
    ]
    
    for idx, etapa in enumerate(etapas_exemplo):
        resultado = EtapaService.criar_etapa(**etapa)
        if resultado['sucesso']:
            etapa_id = resultado['id']
            
            # Atualiza etapa com dados adicionais
            if idx < 4:  # Obra 1 - em andamento
                if idx == 0:  # Construção - concluída
                    EtapaService.atualizar_etapa(
                        etapa_id=etapa_id,
                        tipo=etapa['tipo'],
                        percentual_concluido=100,
                        data_inicio=etapa['data_inicio'],
                        data_final_prevista=etapa['data_final_prevista'],
                        data_final_real="2024-06-25",
                        custo_previsto=etapa['custo_previsto'],
                        custo_real=155000.00,
                        status="Concluída",
                        observacoes=etapa['observacoes']
                    )
                elif idx == 1:  # Hidráulica - em andamento
                    EtapaService.atualizar_etapa(
                        etapa_id=etapa_id,
                        tipo=etapa['tipo'],
                        percentual_concluido=60,
                        data_inicio=etapa['data_inicio'],
                        data_final_prevista=etapa['data_final_prevista'],
                        data_final_real=None,
                        custo_previsto=etapa['custo_previsto'],
                        custo_real=27000.00,
                        status="Em Andamento",
                        observacoes=etapa['observacoes']
                    )
                elif idx == 2:  # Elétrica - em andamento
                    EtapaService.atualizar_etapa(
                        etapa_id=etapa_id,
                        tipo=etapa['tipo'],
                        percentual_concluido=40,
                        data_inicio=etapa['data_inicio'],
                        data_final_prevista=etapa['data_final_prevista'],
                        data_final_real=None,
                        custo_previsto=etapa['custo_previsto'],
                        custo_real=24000.00,
                        status="Em Andamento",
                        observacoes=etapa['observacoes']
                    )
                else:  # Acabamento - não iniciada
                    EtapaService.atualizar_etapa(
                        etapa_id=etapa_id,
                        tipo=etapa['tipo'],
                        percentual_concluido=0,
                        data_inicio=etapa['data_inicio'],
                        data_final_prevista=etapa['data_final_prevista'],
                        data_final_real=None,
                        custo_previsto=etapa['custo_previsto'],
                        custo_real=0,
                        status="Não Iniciada",
                        observacoes=etapa['observacoes']
                    )
            elif idx < 6:  # Obra 2 - em andamento
                progresso = 50 if idx == 4 else 30
                status = "Em Andamento"
                EtapaService.atualizar_etapa(
                    etapa_id=etapa_id,
                    tipo=etapa['tipo'],
                    percentual_concluido=progresso,
                    data_inicio=etapa['data_inicio'],
                    data_final_prevista=etapa['data_final_prevista'],
                    data_final_real=None,
                    custo_previsto=etapa['custo_previsto'],
                    custo_real=etapa['custo_previsto'] * (progresso/100),
                    status=status,
                    observacoes=etapa['observacoes']
                )
            else:  # Obra 3 - concluída
                EtapaService.atualizar_etapa(
                    etapa_id=etapa_id,
                    tipo=etapa['tipo'],
                    percentual_concluido=100,
                    data_inicio=etapa['data_inicio'],
                    data_final_prevista=etapa['data_final_prevista'],
                    data_final_real=etapa['data_final_prevista'],
                    custo_previsto=etapa['custo_previsto'],
                    custo_real=etapa['custo_previsto'] * 0.95,  # 5% de economia
                    status="Concluída",
                    observacoes=etapa['observacoes']
                )
            
            print(f"  ✓ {etapa['tipo']} - Obra {etapa['obra_id']}")
        else:
            print(f"  ✗ Etapa: {resultado['erro']}")
    
    # Summary
    print("\n" + "=" * 60)
    print("  ✅ Dados de exemplo criados com sucesso!")
    print("=" * 60)
    print(f"\nResumo:")
    print(f"  • {len(cliente_ids)} clientes criados")
    print(f"  • {len(obra_ids)} obras criadas")
    print(f"  • {len(etapas_exemplo)} etapas criadas")
    print(f"\nO banco de dados está pronto para uso!")
    print(f"Execute: streamlit run app.py")
    print("=" * 60)


if __name__ == "__main__":
    criar_dados_exemplo()
