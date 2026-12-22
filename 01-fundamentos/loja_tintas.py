import math

tintas_disponiveis = {
    "latas": 80.00,
    "galoes": 25.00    
}
area = float(input('Informe o tamanho da área a ser pintada em m²: '))
litros_tinta = area / 6
tinta = input("Digite o tipo de tinta (Latas 18l ou Galões 3,6l): ")


if tinta not in tintas_disponiveis and area > 0: #se o tipo de tinta não estiver disponível e a área for maior que 0
    print("Tipo de tinta inválido. Por favor, escolha entre Latas 18l ou Galões 3,6l.")
else:
    if tinta == "latas":
        preco_tinta = tintas_disponiveis[tinta]
        quantidade_tintas = math.ceil(litros_tinta / 18) # quantidade de latas necessárias para pintar a área, considerando que cada lata tem 18 litros
    else: # tinta == "galoes"
        preco_tinta = tintas_disponiveis[tinta]
        quantidade_tintas = math.ceil(litros_tinta / 3.6) # quantidade de galões necessários para pintar a área, considerando que cada galão tem 3,6 litros

    preco_total = quantidade_tintas * preco_tinta
    
    print(f"Quantidade de tintas necessárias: {quantidade_tintas}") #arredondado para cima se necessário
    print(f"Preço total: R${preco_total:.2f}")

