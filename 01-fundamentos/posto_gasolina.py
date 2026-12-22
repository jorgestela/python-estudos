litros = float(input("Digite a quantidade de litros vendidos: "))
tipo_combustivel = input("Digite o tipo de combustível (A para álcool, G para gasolina): ").strip().upper()
preco_alcool = 1.90
preco_gasolina = 2.50

if tipo_combustivel not in ["A", "G"] or litros <= 0 :
    print("Tipo de combustível inválido ou quantidade de litros inválida. Por favor, digite A para álcool ou G para gasolina e um valor de litros maior que 0.")
else:   
    if tipo_combustivel == "A":
        if litros <= 20:
            desconto = 0.03
        else:
            desconto = 0.05
        preco_total = litros * preco_alcool * (1 - desconto)
    else: # tipo_combustivel == "G"
        if litros <= 20:
            desconto = 0.04
        else:
            desconto = 0.06
        preco_total = litros * preco_gasolina * (1 - desconto)

    print(f"Preço total a pagar: R${preco_total:.2f}")