operacao = input("Qual seria a operação da sua conta:")

num1 = int(input("\nQual sera o primeiro numero:"))
num2 = int(input("Qual sera o segundo numero:"))

if operacao == "-":
    resultado = num1 - num2
elif operacao == "+":
    resultado = num1 + num2
elif operacao == "/":
    resultado = num1 / num2
elif operacao == "*":
    resultado = num1 * num2
elif operacao == "elevado":
    resultado = num1 ** num2

print (f"A soma de {num1} {operacao} {num2} é igual a {resultado}")