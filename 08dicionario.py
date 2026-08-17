#dicionario é o map do java Map<K,V> key value
#%%
data_name = {"name" : "Art", 
             "cathegory": "bodybuilder",
             "weight": 180.0,
             "listas_como_value": [
                 "Sapato",
                 "Trunk",
                 "Oil"
             ],
             "lista_de_dic_dentro_do_dic": [
                 {"A": 1, "AB": 2},
                 {"B": 2},
                 {"C": 3}
             ]
}

print(data_name.keys())
print(data_name.values())

print(data_name)
data_name["weight"] = 200
data_name["weight"]
print(data_name)
data_name["listas_como_value"][0:]
dic_de_dentro =data_name["lista_de_dic_dentro_do_dic"][0]["A"]
print("=-=-=-", dic_de_dentro)

data_name["new dado"] = "added data"
data_name
print("Itens",  data_name.items())
for i in data_name:
    print(i, " : ", data_name[i])
#%%
for item  in data_name.items():
    print(item)

#%%
for k, v  in data_name.items():
    print(k, " : ", v)
