#kwargs adiciona parametros nomeados
#%%
def calc_imposto(preco: float, taxa_base:float, **kwargs)->float:
    taxa = preco*taxa_base
    for i in kwargs:
        print(i, kwargs[i]) #print(chave, valor)
        taxa+= preco* kwargs[i]
    return taxa
#%%
calc_imposto(1000.3,0.02, nova_taxa=0.3, taxa_nova_2 = 0.1)
#%%
taxa_em_dic = {
    "nova_taxa_1" : 0.09,
    "nova_taxa_2" : 0.5,
    "nova_taxa_3" : 0.03,
    "nova_taxa_4" : 0.2 

}

calc_imposto(100, 0.01, **taxa_em_dic) #O ** abri o dicionário