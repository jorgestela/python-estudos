"""
Exercícios 5 e 6: Análise de crescimento de vendas (1º semestre de 2022 x 2023)
e simulação de cenário sem meses em queda.

Notas práticas:
- A taxa de crescimento segue `valor_novo / valor_antigo - 1`.
- O percentual total deve ser calculado sobre os totais somados (`sum()` + `.values()`),
  nunca somando as taxas mensais.
- Na simulação (Exercício 6), `.copy()` protege os dados reais de 2023.
"""

vendas_22 = {
    "jan": 15000,
    "fev": 15500,
    "mar": 14000,
    "abr": 16600,
    "mai": 16300,
    "jun": 17000,
}
vendas_23 = {
    "jan": 17000,
    "fev": 15000,
    "mar": 17500,
    "abr": 16900,
    "mai": 16000,
    "jun": 18500,
}

# --- Exercício 5: Crescimento mensal e total ---
print("Crescimento mensal (2023 vs. 2022):")
for mes in vendas_22:
    valor_22 = vendas_22[mes]
    valor_23 = vendas_23[mes]
    tx_crescimento = valor_23 / valor_22 - 1
    print(f"- {mes}: {tx_crescimento:.1%}")

total_22 = sum(vendas_22.values())
total_23 = sum(vendas_23.values())

total_crescimento = total_23 - total_22
tx_total = total_23 / total_22 - 1

print(f"\nCrescimento total real: R${total_crescimento:,.2f} ({tx_total:.1%})")

# --- Exercício 6 (Desafio): Cenário empatando os meses em queda ---
vendas_23_simulado = vendas_23.copy()

for mes in vendas_22:
    if vendas_23_simulado[mes] < vendas_22[mes]:
        vendas_23_simulado[mes] = vendas_22[mes]

total_23_simulado = sum(vendas_23_simulado.values())
crescimento_simulado = total_23_simulado - total_22
tx_simulada = total_23_simulado / total_22 - 1

print(f"Crescimento simulado: R${crescimento_simulado:,.2f} ({tx_simulada:.1%})")
