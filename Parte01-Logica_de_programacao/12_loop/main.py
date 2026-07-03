# Tratamento de Exceção
try:
    n = int(input("Número Inteiro: "))

    # Loop
    while n >= 0:
        print(n )
        n -= 1
    pass
except:
    print("ERRO 500")