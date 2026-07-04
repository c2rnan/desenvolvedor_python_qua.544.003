import time
import os

try:
    # Entrada de Dados 
    n = int(input("Informe um número: "))

    # Limpar Terminal 
    os.system("cls" if os.name == "nt" else "clear")

    # Contagem
    while n >= 0:
        print(f"{n}...")
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")
        n -= 1
    
    print("KAABUUUMM!!!!💣💣")

    pass
except Exception as e:
    print(f"Não foi possivel iniciar a contagem. {e}.")