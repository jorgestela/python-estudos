# Prática de Dicionários em Python

# 1. Checagem de chaves e busca reversa com .items()
numbers = {'zero': 0, 'one': 1, 'two': 2}

if 'one' in numbers:
    print(f"{numbers['two']} and {numbers['one']}")

for number, value in numbers.items():
    if value == 2:
        print(f"A chave '{number}' guarda o valor {value}")

# 2. Soma filtrada por categoria: total de notebooks vendidos
vendas_tecnologia = {
    'iphone': 15000,
    'samsung galaxy': 12000,
    'tv samsung': 10000,
    'ps5': 14300,
    'tablet': 1720,
    'ipad': 1000,
    'tv philco': 2500,
    'notebook hp': 1000,
    'notebook dell': 17000,
    'notebook asus': 2450,
}

total_notebooks = 0

for produto, quantidade in vendas_tecnologia.items():
    if 'notebook' in produto.lower():
        total_notebooks += quantidade

print(f"Total de notebooks vendidos: {total_notebooks}")
