usuario = input("Digite seu nome de usuário: ")
senha = input("Digite sua senha: ")

if usuario == "admin":
    if senha == "1234":
        print("Login realizado com sucesso!")
    else:
        print("Senha incorreta!")
else:
    print("Usuário incorreto!")