#%%
print("Calculo de tabuada")
numero_para_calculo = 2
cont = 0
for cont in range(1, 11):
    print(cont, " * ", numero_para_calculo, " = ", cont*numero_para_calculo)
    cont+=1


#%%
count = 1
while count<=10:
    print(count, "*", numero_para_calculo, " = ", count*numero_para_calculo)
    count+=1
print("Fim do while")

#%%
count = 1
while count<=20:
    if count%4==0:
        print("Números divisiveis por 4 até 20: ", count)
    count+=1
print("Fim do while")