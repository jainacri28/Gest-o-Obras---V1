"""
Script para inserir 50 clientes de exemplo no banco de dados.
Execute apenas uma vez: python inserir_50_clientes.py
"""

from services.cliente_service import ClienteService

# Lista de 50 clientes com dados realistas
clientes_dados = [
    {"nome": "Construtora Santos LTDA", "cpf_cnpj": "12.345.678/0001-90", "telefone": "(11) 3001-0002", "email": "contato@construtora-santos.com.br", "endereco": "Rua A, 100 - São Paulo, SP"},
    {"nome": "Engenharia Silva & Associados", "cpf_cnpj": "23.456.789/0001-01", "telefone": "(11) 3002-0003", "email": "contato@engenharia-silva.com.br", "endereco": "Avenida B, 200 - São Paulo, SP"},
    {"nome": "Construções Costa Ltda", "cpf_cnpj": "34.567.890/0001-12", "telefone": "(11) 3003-0004", "email": "contato@construcoes-costa.com.br", "endereco": "Rua C, 300 - Rio de Janeiro, RJ"},
    {"nome": "Projetos Imobiliários Brasil", "cpf_cnpj": "45.678.901/0001-23", "telefone": "(21) 3004-0005", "email": "contato@projetos-imob.com.br", "endereco": "Av. Paulista, 400 - São Paulo, SP"},
    {"nome": "Incorporadora Moderna LTDA", "cpf_cnpj": "56.789.012/0001-34", "telefone": "(31) 3005-0006", "email": "contato@incorporadora-moderna.com.br", "endereco": "Rua D, 500 - Belo Horizonte, MG"},
    {"nome": "Construção Rápida e Segura", "cpf_cnpj": "67.890.123/0001-45", "telefone": "(41) 3006-0007", "email": "contato@construcao-rapida.com.br", "endereco": "Av. E, 600 - Curitiba, PR"},
    {"nome": "Edifícios Contemporâneos S.A.", "cpf_cnpj": "78.901.234/0001-56", "telefone": "(51) 3007-0008", "email": "contato@edificios-contempor.com.br", "endereco": "Rua F, 700 - Porto Alegre, RS"},
    {"nome": "Estruturas e Projetos Brasil", "cpf_cnpj": "89.012.345/0001-67", "telefone": "(85) 3008-0009", "email": "contato@estruturas-projetos.com.br", "endereco": "Avenida G, 800 - Fortaleza, CE"},
    {"nome": "Construtora Premium Ltda", "cpf_cnpj": "90.123.456/0001-78", "telefone": "(71) 3009-0010", "email": "contato@construtora-premium.com.br", "endereco": "Rua H, 900 - Salvador, BA"},
    {"nome": "Desenvolvimento Imobiliário Ltda", "cpf_cnpj": "01.234.567/0001-89", "telefone": "(61) 3010-0011", "email": "contato@desenvolvimento-imob.com.br", "endereco": "Asa Norte, 1000 - Brasília, DF"},
    {"nome": "Obras Especializadas Brasil", "cpf_cnpj": "11.234.567/0001-90", "telefone": "(47) 3011-0012", "email": "contato@obras-especializadas.com.br", "endereco": "Rua I, 1100 - Santa Catarina, SC"},
    {"nome": "Construtora Horizonte Novo", "cpf_cnpj": "22.234.567/0001-01", "telefone": "(62) 3012-0013", "email": "contato@horizonte-novo.com.br", "endereco": "Avenida J, 1200 - Goiás, GO"},
    {"nome": "Edifício e Construções Vitória", "cpf_cnpj": "33.234.567/0001-12", "telefone": "(27) 3013-0014", "email": "contato@edificio-vitoria.com.br", "endereco": "Rua K, 1300 - Vitória, ES"},
    {"nome": "Engenharia Total Brasil LTDA", "cpf_cnpj": "44.234.567/0001-23", "telefone": "(86) 3014-0015", "email": "contato@engenharia-total.com.br", "endereco": "Avenida L, 1400 - Piauí, PI"},
    {"nome": "Construtora Excelência", "cpf_cnpj": "55.234.567/0001-34", "telefone": "(68) 3015-0016", "email": "contato@excelencia.com.br", "endereco": "Rua M, 1500 - Acre, AC"},
    {"nome": "Projetos Estruturais Ltda", "cpf_cnpj": "66.234.567/0001-45", "telefone": "(63) 3016-0017", "email": "contato@projetos-estruturais.com.br", "endereco": "Avenida N, 1600 - Tocantins, TO"},
    {"nome": "Construtora Futuro Ltda", "cpf_cnpj": "77.234.567/0001-56", "telefone": "(92) 3017-0018", "email": "contato@futuro-ltda.com.br", "endereco": "Rua O, 1700 - Amazonas, AM"},
    {"nome": "Construções e Serviços Brasil", "cpf_cnpj": "88.234.567/0001-67", "telefone": "(95) 3018-0019", "email": "contato@construcoes-servicos.com.br", "endereco": "Avenida P, 1800 - Roraima, RR"},
    {"nome": "Edifícações Modernas S.A.", "cpf_cnpj": "99.234.567/0001-78", "telefone": "(97) 3019-0020", "email": "contato@edificacoes-modernas.com.br", "endereco": "Rua Q, 1900 - Amazonas, AM"},
    {"nome": "Construtora Vision Ltda", "cpf_cnpj": "10.234.567/0001-89", "telefone": "(91) 3020-0021", "email": "contato@vision-ltda.com.br", "endereco": "Avenida R, 2000 - Pará, PA"},
    {"nome": "Infraestrutura e Construção", "cpf_cnpj": "12.234.568/0001-90", "telefone": "(98) 3021-0022", "email": "contato@infraestrutura-construcao.com.br", "endereco": "Rua S, 2100 - Maranhão, MA"},
    {"nome": "Construtora Solidez Ltda", "cpf_cnpj": "23.234.568/0001-01", "telefone": "(99) 3022-0023", "email": "contato@solidez-ltda.com.br", "endereco": "Avenida T, 2200 - Amazonas, AM"},
    {"nome": "Obras Premium Engenharia", "cpf_cnpj": "34.234.568/0001-12", "telefone": "(84) 3023-0024", "email": "contato@obras-premium.com.br", "endereco": "Rua U, 2300 - Rio Grande do Norte, RN"},
    {"nome": "Construção Avançada Brasil", "cpf_cnpj": "45.234.568/0001-23", "telefone": "(83) 3024-0025", "email": "contato@construcao-avancada.com.br", "endereco": "Avenida V, 2400 - Paraíba, PB"},
    {"nome": "Construtora Êxito Ltda", "cpf_cnpj": "56.234.568/0001-34", "telefone": "(87) 3025-0026", "email": "contato@exito-ltda.com.br", "endereco": "Rua W, 2500 - Pernambuco, PE"},
    {"nome": "Edifícios Brasil Construção", "cpf_cnpj": "67.234.568/0001-45", "telefone": "(79) 3026-0027", "email": "contato@edificios-brasil.com.br", "endereco": "Avenida X, 2600 - Sergipe, SE"},
    {"nome": "Construtora Realização Ltda", "cpf_cnpj": "78.234.568/0001-56", "telefone": "(82) 3027-0028", "email": "contato@realizacao-ltda.com.br", "endereco": "Rua Y, 2700 - Alagoas, AL"},
    {"nome": "Construções Avante Brasil", "cpf_cnpj": "89.234.568/0001-67", "telefone": "(75) 3028-0029", "email": "contato@avante-brasil.com.br", "endereco": "Avenida Z, 2800 - Bahia, BA"},
    {"nome": "Engenharia e Projetos Ltda", "cpf_cnpj": "90.234.568/0001-78", "telefone": "(73) 3029-0030", "email": "contato@engenharia-projetos.com.br", "endereco": "Rua AA, 2900 - Bahia, BA"},
    {"nome": "Construtora Novo Horizonte", "cpf_cnpj": "01.234.568/0001-89", "telefone": "(74) 3030-0031", "email": "contato@novo-horizonte.com.br", "endereco": "Avenida BB, 3000 - Bahia, BA"},
    {"nome": "Structures Brasil Ltda", "cpf_cnpj": "11.234.568/0001-90", "telefone": "(19) 3031-0032", "email": "contato@structures-brasil.com.br", "endereco": "Rua CC, 3100 - São Paulo, SP"},
    {"nome": "Construtora Monumental", "cpf_cnpj": "22.234.568/0001-01", "telefone": "(16) 3032-0033", "email": "contato@construtora-monumental.com.br", "endereco": "Avenida DD, 3200 - São Paulo, SP"},
    {"nome": "Projetos e Construções Brasil", "cpf_cnpj": "33.234.568/0001-12", "telefone": "(14) 3033-0034", "email": "contato@projetos-construcoes.com.br", "endereco": "Rua EE, 3300 - São Paulo, SP"},
    {"nome": "Construtora Firmeza Ltda", "cpf_cnpj": "44.234.568/0001-23", "telefone": "(18) 3034-0035", "email": "contato@firmeza-ltda.com.br", "endereco": "Avenida FF, 3400 - São Paulo, SP"},
    {"nome": "Edifício Premium Brasil", "cpf_cnpj": "55.234.568/0001-34", "telefone": "(15) 3035-0036", "email": "contato@edificio-premium.com.br", "endereco": "Rua GG, 3500 - São Paulo, SP"},
    {"nome": "Construção Proativa Ltda", "cpf_cnpj": "66.234.568/0001-45", "telefone": "(17) 3036-0037", "email": "contato@proativa-ltda.com.br", "endereco": "Avenida HH, 3600 - São Paulo, SP"},
    {"nome": "Construtora Majestic", "cpf_cnpj": "77.234.568/0001-56", "telefone": "(13) 3037-0038", "email": "contato@construtora-majestic.com.br", "endereco": "Rua II, 3700 - São Paulo, SP"},
    {"nome": "Engenharia Construtiva Brasil", "cpf_cnpj": "88.234.568/0001-67", "telefone": "(12) 3038-0039", "email": "contato@engenharia-construtiva.com.br", "endereco": "Avenida JJ, 3800 - São Paulo, SP"},
    {"nome": "Construtora Apex Ltda", "cpf_cnpj": "99.234.568/0001-78", "telefone": "(11) 3039-0040", "email": "contato@apex-ltda.com.br", "endereco": "Rua KK, 3900 - São Paulo, SP"},
    {"nome": "Obras Inteligentes Brasil", "cpf_cnpj": "10.234.568/0001-89", "telefone": "(32) 3040-0041", "email": "contato@obras-inteligentes.com.br", "endereco": "Avenida LL, 4000 - Minas Gerais, MG"},
    {"nome": "Construtora Renovação", "cpf_cnpj": "12.234.569/0001-90", "telefone": "(33) 3041-0042", "email": "contato@construtora-renovacao.com.br", "endereco": "Rua MM, 4100 - Minas Gerais, MG"},
    {"nome": "Edificações Brasil S.A.", "cpf_cnpj": "23.234.569/0001-01", "telefone": "(34) 3042-0043", "email": "contato@edificacoes-brasil.com.br", "endereco": "Avenida NN, 4200 - Minas Gerais, MG"},
    {"nome": "Construtora Progressista", "cpf_cnpj": "34.234.569/0001-12", "telefone": "(35) 3043-0044", "email": "contato@progressista-ltda.com.br", "endereco": "Rua OO, 4300 - Minas Gerais, MG"},
    {"nome": "Construções Premium Brasil", "cpf_cnpj": "45.234.569/0001-23", "telefone": "(37) 3044-0045", "email": "contato@construcoes-premium.com.br", "endereco": "Avenida PP, 4400 - Minas Gerais, MG"},
    {"nome": "Construtora Prospera", "cpf_cnpj": "56.234.569/0001-34", "telefone": "(38) 3045-0046", "email": "contato@prospera-ltda.com.br", "endereco": "Rua QQ, 4500 - Minas Gerais, MG"},
    {"nome": "Engenharia Dinâmica Brasil", "cpf_cnpj": "67.234.569/0001-45", "telefone": "(39) 3046-0047", "email": "contato@engenharia-dinamica.com.br", "endereco": "Avenida RR, 4600 - Minas Gerais, MG"},
    {"nome": "Construtora Ponte Ltda", "cpf_cnpj": "78.234.569/0001-56", "telefone": "(40) 3047-0048", "email": "contato@ponte-ltda.com.br", "endereco": "Rua SS, 4700 - Minas Gerais, MG"},
    {"nome": "Construção Estratégica Brasil", "cpf_cnpj": "89.234.569/0001-67", "telefone": "(42) 3048-0049", "email": "contato@estrategica-brasil.com.br", "endereco": "Avenida TT, 4800 - Santa Catarina, SC"},
    {"nome": "Construtora Aliança Ltda", "cpf_cnpj": "90.234.569/0001-78", "telefone": "(43) 3049-0050", "email": "contato@alianca-ltda.com.br", "endereco": "Rua UU, 4900 - Paraná, PR"},
]

def inserir_clientes():
    """Insere 50 clientes no banco de dados."""
    sucesso = 0
    falha = 0
    
    print("Iniciando inserção de 50 clientes...")
    print("-" * 60)
    
    for i, cliente in enumerate(clientes_dados, 1):
        resultado = ClienteService.criar_cliente(
            nome=cliente["nome"],
            cpf_cnpj=cliente["cpf_cnpj"],
            telefone=cliente["telefone"],
            email=cliente["email"],
            endereco=cliente["endereco"]
        )
        
        if resultado["sucesso"]:
            print(f"✓ [{i}/50] {cliente['nome']} - ID: {resultado['id']}")
            sucesso += 1
        else:
            print(f"✗ [{i}/50] {cliente['nome']} - Erro: {resultado['erro']}")
            falha += 1
    
    print("-" * 60)
    print(f"Inserção concluída!")
    print(f"✓ Sucesso: {sucesso}")
    print(f"✗ Falhas: {falha}")
    print("-" * 60)

if __name__ == "__main__":
    inserir_clientes()
