produtos = ['iphone', 'galaxy', 'ipad', 'tv', 'máquina de café', 'kindle', 'geladeira', 'adega', 'notebook dell', 'notebook hp', 'notebook asus', 'microsoft surface', 'webcam', 'caixa de som', 'microfone', 'câmera canon']
vendas2019 = [558147, 712350, 573823, 405252, 718654, 531580, 973139, 892292, 422760, 154753, 887061, 438508, 237467, 489705, 328311, 591120]
vendas2020 = [951642, 244295, 26964, 787604, 867660, 78830, 710331, 646016, 694913, 539704, 324831, 667179, 295633, 725316, 644622, 994303]


def criar_dicionario(ent1, ent2, ent3):
    dicionario = {}
    for item1, item2, item3 in zip(ent1, ent2, ent3):
        dicionario[item1] = [item2, item3]
    return dicionario


def calc_crescimento(valor):
    for item, [valor1, valor2] in valor.items():
        tx_crescimento = valor2 / valor1 - 1
        if tx_crescimento >= 0:
            print(f'{item} cresceu {tx_crescimento:.0%}')
        else:
            print(f'{item} caiu {abs(tx_crescimento):.0%}')


dicionario_vendas = criar_dicionario(produtos, vendas2019, vendas2020)

print('\nTAXA DE CRESCIMENTO DE 2020\n')
calc_crescimento(dicionario_vendas)
