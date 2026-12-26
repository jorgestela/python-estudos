# Prática: .items(), .keys(), .values() e ordenação de dicionários

vendas_tecnologia = {
    'notebook asus': 2450,
    'iphone': 15000,
    'samsung galaxy': 12000,
    'tv samsung': 10000,
    'ps5': 14300,
    'tablet': 1720,
    'notebook dell': 17000,
    'ipad': 1000,
    'tv philco': 2500,
    'notebook hp': 1000,
}

# 1. Produtos que venderam mais de 5000 unidades usando .items()
print('--- Produtos com mais de 5.000 unidades vendidas ---')
for produto, qtde in vendas_tecnologia.items():
    if qtde > 5000:
        print(f'{produto} unidades: {qtde:,}')

# 2. Extraindo chaves e valores com .keys() e .values()
# Obs.: essas visões (dict_keys / dict_values) atualizam automaticamente se o dicionário mudar
chaves = vendas_tecnologia.keys()
valores = vendas_tecnologia.values()

print('\n--- Antes da atualização ---')
print(chaves)
print(valores)

vendas_tecnologia['jorgephone'] = 15

print('\n--- Depois de adicionar jorgephone ---')
print(chaves)
print(valores)

# 3. Convertendo para listas comuns para aplicar métodos de lista e cálculos
lista_chaves = list(chaves)
lista_valores = list(valores)

media_vendidos = sum(lista_valores) / len(lista_valores)

print('\n--- Resumo das listas ---')
print(f'Total de produtos: {len(lista_chaves)}')
print(f'Total de registros de vendas: {len(lista_valores)}')
print(f'Média de unidades vendidas: {media_vendidos:.2f}')

# 4. Ordenando as chaves em ordem alfabética
print('\n--- Produtos em ordem alfabética ---')
lista_chaves.sort()

for chave in lista_chaves:
    print(f'{chave}: {vendas_tecnologia[chave]} unidades')
