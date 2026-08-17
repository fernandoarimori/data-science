#%%
def f(x):
    return 1+x
print(f(10))

#juros composto [ f(x) = 1000*1.13^x   ]
def juros_c(salario, taxa, ano):
    return salario*(1+taxa)**ano
print (juros_c(1000, 0.13, 2), "com parâametos")
print (juros_c(taxa=0.13, ano=2, salario=1000), "com parâametos explícitos")

#documentação da função
def juros_c_documentado(salario:float, taxa:float, ano:int)->float:
    """retorna o valor com a taxa combrada depois de um período anual"""
    return salario*(1+taxa)**ano
print(juros_c_documentado(405.5, 0.5,1))
#%%
def ola_mundo():
    print("Hello world!123")

ola_mundo()