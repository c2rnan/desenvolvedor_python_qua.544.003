print("===== Input =====")
nome = input("Nome: ").title()
idade = int(input("Idade: "))
altura = float(input("Altura: ").replace(",","."))

print("")

print("===== Dados =====")
print(f"Seu nome é {nome}.")
print(f"Sua idade é {idade} anos.")
print(f"Sua altura é {altura}.")

print("")

print("===== Type =====")
print(f"{type(nome)}")
print(f"{type(idade)}")
print(f"{type(altura)}")