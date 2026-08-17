#%%
data_list = [43, "Frnando", True, 23]
number_list = [43, 23, 32, 43, 12, 32]
print(data_list)
for i in data_list:
    print(i)

type(data_list)
sum(number_list) #soma não funciona com string
sum(number_list)/len(number_list) #media
min(number_list)
max(number_list)

list_in_list = ["Fernando", 32, ["A", "B", "C"]]
len(list_in_list)
list_in_list[2][0]
data_list[-1]
list_in_list[-1][-1]

#FAtiamento 
#lista [start: stop: step]
number_list[0:3]

list_in_list[-1][-2:]

number_list[:3]
#lista ao contrario
number_list[::-1]
# %%
