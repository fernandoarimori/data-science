#%%
print("Booleanos")
print(True)
print(False)
print(bool(1))
print(bool(0))

#%%
print("COMPARACOES")
print(1>0)
print(bool(1<0))
print(bool(1<=0))
print(bool(1==1))
print("aaa == aaa", "aaa" == "aaa")

#%%
print("=-=-=-=-IF =-=-=-=-")
age = 17
if age >= 18:
    print("Allowed To enter")
else:
    print("You are not allowed to enter")

#%%
print("=-=-=- ELIF =-=--=-")
weight = 130
print("Com seu peso: ")
if weight>=120:
    print("HEAVY WEIGHT BODYBUILDER")
elif weight<120 and weight>=100:
    print("212 BODYBUILDER")
elif weight>=80:
    print("CLASSIC")
else:
    print("NO_CATEGORY")