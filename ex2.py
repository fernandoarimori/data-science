print("EXERCICIO 1 = água")
user_input = input("Que tipo de água você gostaria: natural ou com gás:")
if user_input == "natural":
    print("você escolheu a natural e a conta deu: ", 1.)
elif user_input == "com gás":
    print("você escolheu a com gás e a conta deu: ", 2.5)
else:
    print("comando inválido")

print("EXERCICIO 2 = água com quantidade")
user_input2 = input("Que tipo de água você gostaria: natural ou com gás:")
user_quant = int(input("Quantas unidades gostaria: "))
if user_input2 == "natural":
    print("você escolheu a natural e a conta deu: ", 1. * user_quant)
elif user_input2 == "com gás":
    print("você escolheu a com gás e a conta deu: ", 2.5 * user_quant)
else:
    print("comando inválido")

print("EXERCICIO 2 = SORVETERIA")
# tipo: casquinha 1, cascao 2.5 e cestinha 4.  =-= 
# saber: creme, chocolate, morango =-= 
# cobertura: caramlo 1.5, chocolate 1.5, morango1.5 sem cobertura
# retornar valor
user_tipo = input("Qual casquinha você gostaria (casquinha[1.5], cascão[2.5], cestinha[4.0]): ")
if user_tipo=="cestinha":
    preco_final = float(4.)
elif user_tipo == "cascão":
    preco_final = float(2.5)
elif user_tipo == "casquinha":
    preco_final = float(1.5)
else:
    print("comando inválido")

user_sabor = input("Qual cobertura: creme, chocolate ou morango?")
if user_sabor != "creme" and user_sabor!= "chocolate" and user_sabor != "morango":
    print("comando inválido")

user_cob = input("Selecione uma cobertura caramelo 1.5, chocolate 1.5, pistache sem cobertura: ")
if user_cob=="caramelo" or user_cob=="chocolate" or user_cob=="pistache":
    preco_final = preco_final + 1.5
elif user_cob == "sem cobertura":
    preco_final = preco_final + 0.
else:
    print("comando inválido") 

print("Seu pedido de ", user_tipo, " sabor ", user_sabor, " com cobertura ", user_cob, " deu um total de: ", preco_final)





