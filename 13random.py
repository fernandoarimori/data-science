#%%
import random
random.randint(1,10)


random_list = ["Fernando", "Art", "Derek"]
random.choice(random_list)
random.choices(random_list, weights=[3, 7, 2], k=10)