#Escreva um programa que solicite ao usuário frases para 
# parar de solicitar frases ele pode apenas apertar "enter"
#seu programa deve apresentar cada frase e quantas vezes cada uma foi repetida

frases_valor = {}
while True:
    counter = 0
    user_input = input("Escreva uma frase: ")
    if user_input=="" or user_input=="exit":
        break
    if user_input not in frases_valor.keys():
        frases_valor[user_input] = counter
    frases_valor[user_input]+=1

for k, v in frases_valor.items():
    print("A frase: ", k, " foi repetida ", v, " vezes.")
list_sorted = list(frases_valor.items())
list_sorted.sort(key = lambda x: x[-1],reverse=True)
for i in list_sorted:
    print(i)
