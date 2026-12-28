"""
Exercícios 1 e 2: Sistema de consulta e cadastro de preços em dicionário.

Notas práticas:
- Usa busca direta pela chave (`in`) em vez de loop `for`, evitando percorrer
  todo o dicionário e prevenindo o `RuntimeError: dictionary changed size
  during iteration` ao cadastrar um novo item.
- Normaliza a entrada com `.strip().lower()` e converte o preço para `float`.
"""

precos = {
    "celular": 1500,
    "camera": 1000,
    "fone de ouvido": 800,
    "monitor": 2000,
}

produto_consultado = input("Qual produto deseja consultar? ").strip().lower()

if produto_consultado in precos:
    preco = precos[produto_consultado]
    print(f"O produto {produto_consultado} custa R${preco:.2f}")
else:
    resposta = input(
        f"'{produto_consultado}' não cadastrado. Deseja cadastrar? (S/N) "
    ).strip().lower()

    if resposta in ("s", "sim"):
        produto_novo = input("Qual o nome do produto? ").strip().lower()
        preco_novo = float(
            input("Qual o preço do produto? ").strip().replace(",", ".")
        )
        precos[produto_novo] = preco_novo
        print(f"Produto '{produto_novo}' cadastrado com sucesso!")
        print("Dicionário atualizado:", precos)
    else:
        print("Produto não encontrado. Tente novamente.")
