#Escreva um programa que receba uma lista de números
# do usuário e conte quantas vezes um número
#específico aparece na lista.
#Solicite ao usuário um número e exiba a contage
#%%
list_total = []
list_repeat = []
to_add = 0
while True: 
    input_user = input("Digite um número: ")
    if input_user == "":
        break
    to_add = int(input_user)
    list_total.append(to_add)

for i in list_total:
    counter = 0
    for j in list_total:
        if i==j:
            counter+=1

    if counter>1 and i not in list_repeat:
        list_repeat.append(i)

print("Lista digitados: ", list_total)
print("Lista digitados repetidos são: ") 
for i in list_repeat:
    print(i)

    
# %%
