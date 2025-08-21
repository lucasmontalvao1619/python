numero = int(input("Digite seu número:"))

if numero<0:
    print("Selecione um número positivo.")

else:
    quantidade = len(str(numero))
    print(f"O número",{numero},"tem",{quantidade}, "digitos.")
