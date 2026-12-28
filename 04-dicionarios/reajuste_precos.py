"""
Exercício 3: Reajuste de preços por faixa de valor com comparação antes/depois.

Regras de reajuste:
- Até R$ 1.000: +10%
- Acima de R$ 1.000 até R$ 2.000: +15%
- Acima de R$ 2.000: +20%

Notas práticas:
- Usa `.copy()` antes do loop para preservar os preços originais.
- Altera apenas os valores das chaves existentes (o tamanho do dicionário
  não muda, então não gera `RuntimeError`).
"""

precos = {
    "celular": 1500,
    "camera": 1000,
    "fone de ouvido": 800,
    "monitor": 3000,
}

# Congela uma cópia dos valores originais antes do reajuste
precos_antigos = precos.copy()

for produto, preco in precos.items():
    if preco <= 1000:
        novo_preco = preco * 1.10
    elif preco <= 2000:
        novo_preco = preco * 1.15
    else:
        novo_preco = preco * 1.20

    precos[produto] = round(novo_preco, 2)

print("Comparação de preços (antes x depois):")
for produto in precos:
    antigo = precos_antigos[produto]
    novo = precos[produto]
    diferenca = novo - antigo
    print(f"- {produto}: R${antigo:.2f} -> R${novo:.2f} (+R${diferenca:.2f})")
