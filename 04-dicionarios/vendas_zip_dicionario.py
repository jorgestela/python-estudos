"""
Exercício: Transformar 3 listas (produtos, vendas de 2019 e vendas de 2020)
em um único dicionário usando zip().

Estrutura esperada:
    {'produto': [venda_2019, venda_2020], ...}

Nota sobre a abordagem escolhida (for + zip vs. 2 etapas com dict/zip):
- Na abordagem em 2 etapas:
      vendas = list(zip(vendas2019, vendas2020))
      dicionario_vendas = dict(zip(produtos, vendas))
  cada valor sai como tupla -> (558147, 951642), que é imutável.

- Na abordagem com loop `for` abaixo, cada valor sai como lista -> [558147, 951642].
  Isso atende fielmente à especificação do exercício (manter os valores como listas,
  que podem ser modificadas depois) e mantém o código mais legível.
"""

produtos = [
    'iphone', 'galaxy', 'ipad', 'tv', 'máquina de café', 'kindle',
    'geladeira', 'adega', 'notebook dell', 'notebook hp', 'notebook asus',
    'microsoft surface', 'webcam', 'caixa de som', 'microfone', 'câmera canon'
]
vendas2019 = [
    558147, 712350, 573823, 405252, 718654, 531580, 973139, 892292,
    422760, 154753, 887061, 438508, 237467, 489705, 328311, 591120
]
vendas2020 = [
    951642, 244295, 26964, 787604, 867660, 78830, 710331, 646016,
    694913, 539704, 324831, 667179, 295633, 725316, 644622, 994303
]

dicionario_vendas = {}

for produto, venda_2019, venda_2020 in zip(produtos, vendas2019, vendas2020):
    dicionario_vendas[produto] = [venda_2019, venda_2020]

print(dicionario_vendas)

# Alternativa em 2 etapas (gera tuplas como valores em vez de listas):
# vendas = list(zip(vendas2019, vendas2020))
# dicionario_vendas_tuplas = dict(zip(produtos, vendas))
