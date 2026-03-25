# Lista que armazena os usuários (estrutura de dados: lista)
usuarios = []

# Função para cadastrar usuário
def cadastrar():
    # Exibe título da função
    print("\n--- Cadastro de Usuário ---")
    
    # Captura o nome digitado pelo usuário (tipo string)
    nome = input("Digite o nome: ")
    
    # Captura a idade e converte para inteiro
    idade = int(input("Digite a idade: "))
    
    # Captura o email (string)
    email = input("Digite o email: ")
    
    # Criando um dicionário com os dados do usuário
    usuario = {
        "nome": nome,   # chave "nome" recebe o valor da variável nome
        "idade": idade, # chave "idade" recebe a idade
        "email": email  # chave "email" recebe o email
    }
    
    # Adiciona o dicionário na lista de usuários
    usuarios.append(usuario)
    
    # Mensagem de confirmação
    print("Usuário cadastrado com sucesso.")


# Função para listar usuários
def listar():
    # Exibe título
    print("\n--- Lista de Usuários ---")
    
    # Verifica se a lista está vazia
    if len(usuarios) == 0:
        print("Nenhum usuário cadastrado.")
        return  # sai da função
    
    # Percorre a lista de usuários com índice (i) e valor (user)
    for i, user in enumerate(usuarios):
        
        # Mostra o número do usuário
        print(f"\nUsuário {i + 1}")
        
        # Exibe os dados do dicionário
        print(f"Nome: {user['nome']}")
        print(f"Idade: {user['idade']}")
        print(f"Email: {user['email']}")


# Função para buscar usuário
def buscar():
    print("\n--- Buscar Usuário ---")
    
    # Captura o nome que será buscado
    nome_busca = input("Digite o nome: ")
    
    # Variável de controle (booleano)
    encontrado = False
    
    # Percorre todos os usuários
    for user in usuarios:
        
        # Compara ignorando maiúsculas/minúsculas
        if user["nome"].lower() == nome_busca.lower():
            
            # Mostra os dados se encontrar
            print("\nUsuário encontrado:")
            print(f"Nome: {user['nome']}")
            print(f"Idade: {user['idade']}")
            print(f"Email: {user['email']}")
            
            # Marca como encontrado
            encontrado = True
    
    # Se não encontrou ninguém
    if not encontrado:
        print("Usuário não encontrado.")


# Função para atualizar usuário
def atualizar():
    print("\n--- Atualizar Usuário ---")
    
    # Captura o nome do usuário que será atualizado
    nome_busca = input("Digite o nome do usuário: ")
    
    # Percorre a lista
    for user in usuarios:
        
        # Se encontrar o usuário
        if user["nome"].lower() == nome_busca.lower():
            
            print("Digite os novos dados:")
            
            # Atualiza os valores no dicionário
            user["nome"] = input("Novo nome: ")
            user["idade"] = int(input("Nova idade: "))
            user["email"] = input("Novo email: ")
            
            print("Usuário atualizado.")
            return  # sai da função
    
    # Caso não encontre
    print("Usuário não encontrado.")


# Função para remover usuário
def remover():
    print("\n--- Remover Usuário ---")
    
    # Captura o nome a ser removido
    nome_busca = input("Digite o nome: ")
    
    # Percorre a lista
    for user in usuarios:
        
        # Se encontrar o usuário
        if user["nome"].lower() == nome_busca.lower():
            
            # Remove o usuário da lista
            usuarios.remove(user)
            
            print("Usuário removido.")
            return  # sai da função
    
    # Caso não encontre
    print("Usuário não encontrado.")


# Menu principal do sistema
def menu():
    
    # Loop infinito (só para quando o usuário escolher sair)
    while True:
        
        # Exibe o menu
        print("\n=== SISTEMA DE CADASTRO ===")
        print("1 - Cadastrar usuário")
        print("2 - Listar usuários")
        print("3 - Buscar usuário")
        print("4 - Atualizar usuário")
        print("5 - Remover usuário")
        print("0 - Sair")
        
        # Captura a opção escolhida
        opcao = input("Escolha uma opção: ")
        
        # Estrutura condicional para cada opção
        if opcao == "1":
            cadastrar()  # chama função cadastrar
            
        elif opcao == "2":
            listar()  # chama função listar
            
        elif opcao == "3":
            buscar()  # chama função buscar
            
        elif opcao == "4":
            atualizar()  # chama função atualizar
            
        elif opcao == "5":
            remover()  # chama função remover
            
        elif opcao == "0":
            print("Encerrando sistema...")
            break  # encerra o loop
        
        else:
            print("Opção inválida.")


# Inicia o sistema chamando o menu
menu()