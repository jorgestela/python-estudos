meta = 10000
vendas = [
    ('João', 15000),
    ('Julia', 27000),
    ('Marcus', 9900),
    ('Maria', 3750),
    ('Ana', 10300),
    ('Alon', 7870),
]

vendedor_mais_vendeu = ''
maior_venda = 0

for vendedor, total_vendas in vendas:
    if total_vendas >= meta:
        print(f'O vendedor {vendedor} bateu a meta! Vendeu R${total_vendas:.2f}')

    if total_vendas > maior_venda:
        maior_venda = total_vendas
        vendedor_mais_vendeu = vendedor

print(f'\nO vendedor que mais vendeu foi {vendedor_mais_vendeu} com a maior venda de R${maior_venda:.2f}')
