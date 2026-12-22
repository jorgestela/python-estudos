vendas_produtos = [
    ('iphone', 558147, 951642),
    ('galaxy', 712350, 244295),
    ('ipad', 573823, 26964),
    ('tv', 405252, 787604),
    ('máquina de café', 718654, 867660),
    ('kindle', 531580, 78830),
    ('geladeira', 973139, 710331),
    ('adega', 892292, 646016),
    ('notebook dell', 422760, 694913),
    ('notebook hp', 154753, 539704),
    ('notebook asus', 887061, 324831),
    ('microsoft surface', 438508, 667179),
    ('webcam', 237467, 295633),
    ('caixa de som', 489705, 725316),
    ('microfone', 328311, 644622),
    ('câmera canon', 591120, 994303),
]

produto_maior_tx = ''
maior_tx = 0

produto_menor_tx = ''
menor_tx = float('inf')

produto_pior_tx = ''
pior_tx = float('inf')

print('\nRelatório de crescimento anual de produtos do ecommerce:\n')

for produto, vendas2019, vendas2020 in vendas_produtos:
    taxa_de_crescimento = vendas2020 / vendas2019 - 1

    if vendas2020 > vendas2019:
        print(
            f'Produto: {produto} - Vendas de 2019: {vendas2019:,} - '
            f'Vendas de 2020: {vendas2020:,} - Taxa de crescimento: {taxa_de_crescimento:.1%}'
        )

        if taxa_de_crescimento > maior_tx:
            maior_tx = taxa_de_crescimento
            produto_maior_tx = produto

        if taxa_de_crescimento < menor_tx:
            menor_tx = taxa_de_crescimento
            produto_menor_tx = produto

    if taxa_de_crescimento < pior_tx:
        pior_tx = taxa_de_crescimento
        produto_pior_tx = produto

print(f'\nO produto que mais cresceu foi {produto_maior_tx} com uma taxa de crescimento de {maior_tx:.1%}')
print(f'O produto que menos cresceu foi {produto_menor_tx} com uma taxa de {menor_tx:.1%}')
print(f'A pior taxa de crescimento foi {pior_tx:.1%} referente ao produto {produto_pior_tx}')
