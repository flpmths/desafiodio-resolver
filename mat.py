num1 = int(input("Digite o primeiro numero: "))
num2 = int(input("Digite o segundo numero: "))
operacao = input("Digite a operacao (+, -, *, /): ")

if operacao == "+":
    print(("Resultado:",num1 + num2))
elif operacao == "-":
    print(("Resultado:",num1 - num2))
elif operacao == "*":
    print(("Resultado:",num1 * num2))
elif operacao == "/":
    if num2 != 0:
        print(("Resultado:",num1 / num2))
    else:
        resultado = "Erro: Divisao por zero"
        print(resultado)
else:
    print("Erro: Operacao invalida")