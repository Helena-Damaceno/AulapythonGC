import random

cardapio ={
    "chocolate": 5.0,
    "baunilha": 4.5,
    "morango": 1.0,
    "flocos": 9.0,
}

brindes = ["Canudo", "Canudo personalizado", "Gelo", "Badge", "Diabetes"]

def mostrar_cardapio():
    print("---- Cardápio de sorvetes S2 ----")
    for sabor, preco in cardapio.items():
        print(f"{sabor.title()}: R$ {preco:.2f}")

def fazer_pedido():
    total = 0
    pedido = []


    while True:
        sabor = input("Escolha o sabor: (digite fechar para finalizar): ")
        if sabor == "fechar":
            break
        elif sabor in cardapio:
            total += cardapio[sabor]
            pedido.append(sabor)
            print(f"{sabor} adicionado!")
        else:
            print("Sabor indisponivel. Escolha um sabor do cardápio.")

    return pedido, total

mostrar_cardapio()
pedido, total = fazer_pedido()
print (f"Seu pedido: {pedido}")
print(f"Total: R$ {total:.2f}")

if total >=15:
    print(f"Parabéns!!!!!! tu ganhou um brinde: {random.choice(brindes)}")