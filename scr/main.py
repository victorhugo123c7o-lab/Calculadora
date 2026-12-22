import Dados
import raiz_quadrada

while True:
#pergunta a operação
    operacao = input("Qual seria a operação da sua conta:")

    for i in operacao.split():
        if i in Dados.lista_adicao:
            operacao = "+"
        elif i in Dados.lista_subtracao:
            operacao = "-"
        elif i in Dados.lista_divisao:
            operacao = "/"
        elif i in Dados.lista_multiplicacao:
            operacao = "*"
        elif i in Dados.lista_elevado:
            operacao = "elevado"
        elif i == "raiz":
            raiz_quadrada.Raiz()
        

    if not operacao in ['+','-','/','*','elevado', ""]:
        break


    #pergunta os numeros
    try:
        num1 = float(input("\nQual sera o primeiro numero:"))
        num2 = float(input("Qual sera o segundo numero:"))
    except ValueError:
        print ("\nOps parece que você não digitou numeros...\n")
        continue


    #Realizador das operações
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
    try:
        #mostra as contas e resultados
        print (f"A soma de {num1} {operacao} {num2} é igual a {resultado}")
        break
    except NameError:
        print ("\nOps parece que você Digitou uma operação invalida...\n")
        continue
input('precione enter para sair')