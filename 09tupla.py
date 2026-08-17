#%%
data_name =  ["a", "b", "c"]
tupla_name =  ("a", "b", "c",["list1", "list2", "list3"]) #( ) no lugar de [ ]

data_name.append("d")

print(data_name)


#Tupla é uma lista imutável, se pronuncia tuple em inglês


print(data_name, " : ", tupla_name)
data_name.append("ABC")
print(data_name, " -> appended" , " : ", tupla_name)
data_name.remove("a")
print(data_name, " -> removed" , " : ", tupla_name)
tupla_name[-1].remove("list1")
print(data_name, " -> removed" , " : ", tupla_name, " -> removed from list")

