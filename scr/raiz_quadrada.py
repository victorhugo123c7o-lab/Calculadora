def Raiz():
    while True:
        print ("Calculo de Raiz Quadrada")
        try:
            numero = float(input(">"))
        except ValueError:
            print ("Deve digitar apenas numeros")
            continue
        raiz = numero ** 0.5
        print(f"A raiz de {numero} é igual a {raiz:.3}")
        break