# Solicitando o nome e a idade da pessoa
‎nome = input("Digite seu nome: ")
‎idade = int(input("Digite sua idade: "))
‎
‎# Calculando o ano em que a pessoa terá 50 anos
‎from datetime import datetime
‎ano_atual = datetime.now().year
‎anos_restantes = 80 - idade
‎ano_futuro = ano_atual + anos_restantes
‎
‎# Exibindo o resultado
‎print(f"{nome}, você terá 80 anos no ano de {ano_futuro}.")
‎
