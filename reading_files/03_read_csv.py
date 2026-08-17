#%%
file_name = "data.csv"
dic_csv = {}

with open(file_name) as ope_file:
    data = ope_file.readlines()

print(data) #cada linha é um registro do data

for i in data:
    print(i)

data[0]
keys = data[0].strip("\n").split(";") #transformando line em uma lista de chaves
keys

list_keys = list(keys)


for i in data:
    sorted_data = i.strip("\n").split(";")
    if i==data[0]:
        for j in sorted_data:
            dic_csv[j] =[]

for v in data[1:]:
    counter = 0
    sorted_itens = v.strip("\n").split(";")
    for i in sorted_itens:
        dic_csv[list_keys[counter]].append(i)
        counter+=1

print(dic_csv)


##media de idade
idade = list(dic_csv["age"])


for i in range(0, len(idade)):
    idade[i] = int(idade[i])
media_idade = sum(idade)/len(idade)
print(media_idade)