import math

# Tratamento de Exceçõe
try:
    while True:
        r = float(input("Informe o valor do raio: ").replace(",", "."))

        # Calcular aréa do circulo
        area = math.pi * r ** 2

        # Saída de Dados
        print(f"Área do círculo: {area:.2f}m².")

        print("")

        print("=== MENU ===")
        print("1. Calcular área de outro círculo")
        print("2. Sair do Programa")
        print("============")

        print("")

        opcao = input("Informe sua opção: ").strip()

        match opcao:
            case "1":
                continue
            case "2":
                print("Encerrando Sistema...")
                break
            case _:
                print("Opção inválida!")
                continue
    pass
except Exception as e:
    print(f"Não foi possivel calcular. {e}.")