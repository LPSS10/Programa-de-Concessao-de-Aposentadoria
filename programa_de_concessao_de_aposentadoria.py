# Programa de concessão de aposentadoria

print("Programa para avaliação de concessão de aposentadoria")
print("Para verificar preencha os seus dados:")

nome = input("Digite o seu nome: ").strip()
sexo = input("Digite o seu sexo (M ou F): ").strip().upper()
idade_texto = input("Digite a sua idade: ").strip()

if not idade_texto.isdigit():
    print("Entrada inválida! Digite um valor numérico inteiro para a idade.")
    raise SystemExit(1)

idade = int(idade_texto)

# Regra para sexo masculino
if sexo == "M":
    if idade >= 65:
        print(f"Parabéns {nome}! Aposentadoria concedida!!!")
    else:
        anos_restantes = 65 - idade
        print(
            f"Que pena {nome}, ainda não foi possível conceder a sua aposentadoria, "
            f"aguarde mais {anos_restantes} anos."
        )

# Regra para sexo feminino
elif sexo == "F":
    if idade >= 60:
        print(f"Parabéns {nome}! Aposentadoria concedida!!!")
    else:
        anos_restantes = 60 - idade
        print(
            f"Que pena {nome}, ainda não foi possível conceder a sua aposentadoria, "
            f"aguarde mais {anos_restantes} anos."
        )

else:
    print("Você digitou uma opção inválida, tente de novo com M ou F!")
