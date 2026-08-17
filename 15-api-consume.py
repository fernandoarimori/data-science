#%%
import requests
import json
from tqdm import tqdm

import pandas as pd

url_study = "https://viacep.com.br/ws/{cep}/json/"
first_request = requests.get(url_study)
first_request.text
new_cep = [
    "01310-100",   
    "20040-010", 
    "30140-100",
    "08790-020",
    "08717-260"
]

data_get = []
for i in tqdm(new_cep):
    check_cep = requests.get(url_study.format(cep=i))
    if check_cep.status_code == 200:
        data_get.append(check_cep.json())

data_get
#%%
dataset = pd.DataFrame(data_get)
dataset

# %%

#%%
dataset.to_csv("ceps.csv", sep=";")

with open("ceps.json", mode="w", encoding='utf-8') as write_file:
    json.dump(data_get, write_file, ensure_ascii=False, indent=4)

# %%
