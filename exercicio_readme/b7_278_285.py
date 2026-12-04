password = int(input("Digite a senha:"))
nome = input("Digite o nome:")

if password == 123456:
    if nome == "Hariton":
        print("acesso liberado")
    else:
        print(" nome incorreto")
else:
    print("senha incorreta")            