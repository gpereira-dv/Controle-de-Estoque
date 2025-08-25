estoque = []

def adicionar_produto():
    nome = input("Digite o nome do produto: ").strip().title()

    for produto in estoque:
        if isinstance(produto, dict) and produto.get("nome") == nome:
            print(f"O produto '{nome}' já está cadastrado no estoque.")
            return

    try:
        preco = float(input("Digite o preço do produto: "))
        quantidade = int(input("Digite a quantidade em estoque: "))
    except ValueError:
        print("Erro: preço ou quantidade inválidos.")
        return

    novo_produto = {"nome": nome, "preco": preco, "quantidade": quantidade}
    estoque.append(novo_produto)
    print(f"Produto {nome} adicionado ao estoque com sucesso!")

def atualizar_produto():
    nome = input("Digite o nome do produto que deseja atualizar: ").strip().title()

    for produto in estoque:
        if produto["nome"] == nome:
            try:
                novo_preco = float(input("Digite o novo preço que gostaria de adicionar ao produto: "))
                nova_quantidade = int(input("Digite a nova quantidade que deseja adicionar ao estoque: "))
            except ValueError:
                print("Erro: preço ou quantidade inválidos.")
                return

            
            produto["preco"] = novo_preco
            produto["quantidade"] = nova_quantidade
            print(f"Produto {nome} atualizado com sucesso!")
            return
    
    print("Produto não encontrado no estoque.")           

def visualizar_estoque():
    if not estoque:
        print("Estoque vazio.")
        return

    print("\n--- ESTOQUE ATUAL ---")
    for produto in estoque:
        print(f"Nome: {produto['nome']}, Preço: R${produto['preco']:.2f}, Quantidade: {produto['quantidade']}")
    print("----------------------")

def excluir_produto():
    nome = input("Digite o nome do produto que deseja excluir: ").strip().title()

    for produto in estoque:
        if produto["nome"] == nome:
            estoque.remove(produto)
            print(f"Produto {nome} removido do estoque com sucesso!")
            return
    
    print("Produto não encontrado no estoque.")

def menu():
    while True:
        print("\n=== MENU DO SISTEMA DE ESTOQUE ===")
        print("1. Adicionar Produto")
        print("2. Atualizar Produto")
        print("3. Excluir Produto")
        print("4. Visualizar Estoque")
        print("5. Sair")

        opcao = input("Escolha uma opção (1-5): ").strip()

        if opcao == '1':
            adicionar_produto()
        elif opcao == '2':
            atualizar_produto()
        elif opcao == '3':
            excluir_produto()
        elif opcao == '4':
            visualizar_estoque()
        elif opcao == '5':
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")

menu()