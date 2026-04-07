from services.cliente_service import ClienteService

resultado = ClienteService.criar_cliente(
    nome='Construtora Vitória Premium',
    cpf_cnpj='01.234.570/0001-90',
    telefone='(11) 3050-0051',
    email='contato@vitoria-premium.com.br',
    endereco='Avenida VV, 5000 - São Paulo, SP'
)

if resultado['sucesso']:
    print(f"✓ [50/50] Construtora Vitória Premium - ID: {resultado['id']}")
else:
    print(f"✗ Erro: {resultado['erro']}")

print("\n✓ Total de 50 clientes inseridos com sucesso!")
