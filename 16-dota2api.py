#%%
import requests
import pandas as pd

# url = "https://api.opendota.com/api/proPlayers"

dp = pd.read_csv("pro_players_dota2.csv", sep=";")
dic_dota_data = dp.to_dict(orient="list")

print(dic_dota_data)
nigma_player = dp[dp["team_name"] == "Nigma"]
print(nigma_player)