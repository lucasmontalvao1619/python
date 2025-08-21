senha = "java"
correto = str(input("Digite sua senha:"))

while correto != senha:
    print("Senha incorreta, tente novamente")
    correto = input("Digite sua senha:")
    
print("Acesso permitido")