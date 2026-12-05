
# Lista de produtos (tuplas)
produtos = [
    ("Notebook", 2500.00),
    ("Mouse", 80.00),
    ("Teclado", 150.00),
    ("Monitor", 900.00)
]

pedido = []

# Mostrar produtos
def mostrar_produtos():
    for i, produto in enumerate(produtos):
        print(f"{i + 1} - {produto[0]} - R$ {produto[1]:.2f}")

# Adicionar produto
def adicionar():
    mostrar_produtos()
    codigo = int(input("Digite o número do produto: ")) - 1

    if 0 <= codigo < len(produtos):
        pedido.append(produtos[codigo])
        print("Produto adicionado!")
    else:
        print("Produto inválido!")

# Excluir produto
def excluir():
    mostrar_pedido()

    codigo = int(input("Digite o número do item: ")) - 1

    if 0 <= codigo < len(pedido):
        pedido.pop(codigo)
        print("Produto excluído!")
    else:
        print("Item inválido!")

# Mostrar pedido
def mostrar_pedido():
    total = 0

    for i, produto in enumerate(pedido):
        print(f"{i + 1} - {produto[0]} - R$ {produto[1]:.2f}")
        total += produto[1]

    print(f"Total: R$ {total:.2f}")

# Menu principal
while True:
    print("\n===== LOJA VIRTUAL =====")
    print("1 - Ver produtos")
    print("2 - Adicionar produto")
    print("3 - Excluir produto")
    print("4 - Ver pedido")
    print("5 - Finalizar pedido")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        mostrar_produtos()

    elif opcao == "2":
        adicionar()

    elif opcao == "3":
        excluir()

    elif opcao == "4":
        mostrar_pedido()

    elif opcao == "5":
        print("\n===== PEDIDO FINALIZADO =====")
        mostrar_pedido()
        break

    elif opcao == "0":
        print("Saindo da loja...")
        break

    else:
        print("Opção inválida!")