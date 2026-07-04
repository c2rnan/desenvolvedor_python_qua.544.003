# Importação da Biblioteca 
import os

# Laço de Repetição
while True:
    # Limpar Terminal
    os.system("cls" if os.name == "nt" else "clear")

    # Entrada de Dados
    nome = input("Informe o nome: ").strip().title()
    idade = int(input("Informe a idade: "))
    cpf = input("Informe o CPF: ").strip()
    email = input("Informe o e-mail: ").strip().lower()

    os.system("cls" if os.name == "nt" else "clear")

    # Saída de Dados
    print(f"Nome: {nome}")
    print(f"Idade: {idade}")
    print(f"CPF: {cpf}")
    print(f"E-mail: {email}")

    # Menu 
    print("=== MENU ===")
    print("1. Informar dados de outro usuário")
    print("2. Sair do programa")

    opcao = input("Informe a opção desejada: ").strip()

    match opcao:
        case "1":
            continue
        case "2":
            print("Encerrando programa...")
            break
        case _:
            print("Opção inválida!")
            continue