#Construa um programa que realiza o sorteio de um número ente 1 e 15
# o usuário terá 3 chances de acertar o valor 
#A cada tentativa você deve informar se o chute é maior ou menor que o número sorteado
#Caso o usuário acerte, dê os parabens
#%%
import random

tentativas =  3;
while tentativas!=0:
    input_user =  int(input("Digite um número entre 1 e 15: "))
    if input_user<1 or input_user>15:
        print("Comando inválido, tente novamente")
        break
    numero_sorteado = random.randint(1, 15)

    if input_user>numero_sorteado:
        print("O número sorteado", numero_sorteado, " é menor que ", input_user)
    elif input_user<numero_sorteado:
        print("O número sorteado", numero_sorteado, " é maior que ", input_user)
    else:
        print("Prbns o número sorteado é o seu, ", numero_sorteado, " -> ", input_user)
        break
    tentativas-=1
    if tentativas==0 and numero_sorteado!=input_user:
        print("Infelizmente suas tentativas acabaram")
        break
    print("Você tem mais ", tentativas, " tentativas")
# %%
  

