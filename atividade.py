import random

def rolar_dados(lados):
    return random.randint(1, lados)

def escolher_dados():
    print("Escolha um dos dados:")
    print("1 - D4")
    print("2 - D6")
    print("3 - D8")
    print("4 - D10")
    print("5 - D12")
    print("6 - D20")
    dados = {
        1 : 4,
        2 : 6,
        3: 8,
        4: 10,
        5:12,
        6:20
    }
    opcao = input("Digite a opção: ")

    return dados.get(opcao,6)

def jogar():
    acertos = 0
    lados = escolher_dados()
    for i in range(4):
       predicao = rolar_dados(lados)
       dados = int(input("Digite o valor entre 1 e {lados}: "))
       if dados == predicao:
          print("Acerto")
          acertos += 1
       else:
          print("Erro")
          print(f"Valor previsto {predicao}")

    print(f"Acertos: {acertos}")
jogar()