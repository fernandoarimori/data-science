#Escreva um programa que crie um dic com nome de frutas
# como chaves e seus respectivos preços como vlaores. Solicite
# ao usuário o nome de uma fruta e exiba o preço correspondente

data_fruit = {
    "apple" : 1.5,
    "banana" : 2.75,
    "grape" : 1.9,
    "pear" : 1.25,
    "orange" : 0.65,
    "lemon" : 1.25,
    "goiaba" : 2.15,
    "pineapple" : 3.2,
    "jaca" : 5.8
    }

while True:
    user_input = input("selecione uma fruta: ")
    if user_input=="" or user_input=="exit":
        break
    for k, v in data_fruit.items():
        if user_input==k:
            print("O valor da fruta ", k, " é de ", v)
print("Fim do programa")