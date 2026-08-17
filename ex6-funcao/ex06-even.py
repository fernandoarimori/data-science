#Faça um programa que receba um número e verifique se o mesmo
# é ímpar ou par e exita "o número x é ímpar" ou "o número x é par"
def impa_par(x:int)->str:
    if x%2==0:
        return print("O número ", x, " é par")
    return  print("O número ", x, " é ímpar")


while True:
    user_input = input("Digite um núnero: ")
    if user_input=="" or user_input=="exit":
        break
    user_converted = int(user_input)
    impa_par(user_converted)
print("Fim do programa")

