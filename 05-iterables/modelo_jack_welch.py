"""
Exercício de Iterables — Modelo Jack Welch (GE)
Classificação de vendedores em:
- Classe A: 10% melhores
- Classe B: 80% intermediários
- Classe C: 10% piores
"""

funcionarios = [
    'Maria', 'José', 'Antônio', 'João', 'Francisco', 'Ana', 'Luiz',
    'Paulo', 'Carlos', 'Manoel', 'Pedro', 'Francisca', 'Marcos',
    'Raimundo', 'Sebastião', 'Antônia', 'Marcelo', 'Jorge', 'Márcia', 'Geraldo'
]
vendas = [
    2750, 1900, 1500, 1200, 1111, 1100, 999, 900, 880, 870,
    800, 800, 450, 400, 300, 300, 120, 90, 80, 70
]

# Emparelha vendas e nomes e ordena do maior para o menor valor
ranking = sorted(zip(vendas, funcionarios), reverse=True)

# Cortes dinâmicos (10% / 80% / 10%)
total = len(ranking)
corte_a = int(total * 0.10)
corte_c = total - corte_a

print('\nFuncionários Classe A (Top 10%):')
for i in range(0, corte_a):
    venda, nome = ranking[i]
    print(f'- {nome}: R$ {venda}')

print('\nFuncionários Classe B (80%):')
for i in range(corte_a, corte_c):
    venda, nome = ranking[i]
    print(f'- {nome}: R$ {venda}')

print('\nFuncionários Classe C (10% inferiores):')
for i in range(corte_c, total):
    venda, nome = ranking[i]
    print(f'- {nome}: R$ {venda}')
