# === TREM FANTASMA ===
try:
    while True:
        nome = input("Informe o Nome: ").strip().title()
        idade = int(input("Informe a Idade: "))
        altura = float(input("Informe a Altura: ").replace(",", "."))

        if idade >= 12 and altura >= 1.25:
            print(f"- {nome} está liberado -")
        else:
            print(f"- Acesso negado de {nome} proibida -")
        
        print("")
        print("===== OPÇÕES =====")
        print("1 - Passar novo Pagante.")
        print("2 - Encerrar programa.")
        print("==================")
        print("")

        opcao = input("Informe a opção desejada: ").strip()

        match opcao:
            case "1":
                continue
            case "2":
                print("Encerrando programa...")
                break    
            case _:
                print("Opcão inválida!")
                continue    
except:
    print("ERRO 1001")