import json
import os

def carregar_cardapio():
    if not os.path.exist("cardapio.json"):
        return[]

    with open("cardapio.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

def menu():
    print("\n---MENU DE EDIÇÃO DO CARDÁPIO---")
    print("|1. Cadastrar         |")
    print("|2. Listar            |")
    print("|3. Atualizar         |")
    print("|4. Deletar           |")
    print("|0. Sair              |")
    print("-----------------------")

def escolherTipAlimento():
    print("Tipo de alimetos oferecidos: ")
    print("1. Comida")
    print("2. Bebida")

    opcao = int(input("Escolha um para editar os pratos: "))

    if opcao == 1:
        return "comidas"
    if opcao == 2:
        return "bebidas"
    else:
        print("Opção inválida.")
        return

def salvarCardapio(cardapio):
    with open("cardapio.json", "w", encoding="utf-8") as arquivo:
        json.dump(cardapio, arquivo, indent=2, ensure_ascii=False)

def adicionar():
    tipo = escolherTipAlimento()
    if not tipo:
        return
    
    nome = input("Diga o nome do novo prato: ")
    input("Diga-me os ingredientes digite separando eles com vírgula ',' ")
    ingredientes = input("Ingredientes: ")
    preco = int(input("Diga-me o preço desse prato: "))

    cardapio = carregar_cardapio()

    cardapio[tipo].append({
        "nome": nome,
        "ingredientes": ingredientes,
        "preco": preco
    })

    salvarCardapio(cardapio)
    print("Você adicino um novo ingredient ao cardápio!")    


def listar():
    tipo = escolherTipAlimento()

    if not tipo:
        return
    
    cardapio = carregar_cardapio()
    print(f"\nLista de {tipo.upper}:")

    # Percorrer a lista e printá-la na tela
    for index, cardapio in enumerate(cardapio[tipo], start=1):
        print(f"{index}. {cardapio["nome"]}: {cardapio["ingredientes"]} - {cardapio["preco"]}")

def atualizar():
    tipo = escolherTipAlimento()
    if not tipo:
        return

    cardapio = carregar_cardapio()
    num_alimento = int(input("Diga-me o número do prato no cardápio")) - 1

    if 0 <= num_alimento <len(cardapio[tipo]):
        nome = input("Digite o novo nome do prato: ")
        ingredientes = input("Digite os novos ingredientes do novo prato: ")
        preco = int(input("Diga-me o novo preço do prato: "))

        ingredientes[tipo][num_alimento] = {
            "nome": nome,
            "ingredientes": ingredientes,
            "preco": preco
        }

        salvarCardapio(cardapio)
        print("Atualização feita com sucesso")

    else:
        print("Número do prato inválido!")


def excluir():
    tipo = escolherTipAlimento()

    if not tipo:
        return
    
    cardapio = carregar_cardapio()
    
    index = int(input("Index do prato; ")) -1

    if 0 <= index < len(cardapio[tipo]):
        cardapio[tipo].pop(index)

        salvarCardapio(cardapio)
        print("Prato excluído")
    else:
        print("Índice inválido")

def main():
    while True:
        menu()

        opcao = input("Escola uma opção: ")

        if opcao == "1":
            adicionar()
        elif opcao == "2":
            listar()
        elif opcao == "3":
            atualizar()
        elif opcao == "4":
            excluir()
        elif opcao == "0":
            print("Encerrando programa...")
            break
        else:
            print("Escolha uma opção válida")

main()