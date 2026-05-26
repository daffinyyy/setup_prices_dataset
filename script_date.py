import os
import pandas as pd

pasta = "precos\historical-ram-deals-data"

dfs = []

for arquivo in os.listdir(pasta):

    if arquivo.endswith(".json"):

        caminho = os.path.join(pasta, arquivo)

        df = pd.read_json(caminho)

        data = os.path.splitext(arquivo)[0]

        df["date"] = data

        dfs.append(df)

df_final = pd.concat(dfs, ignore_index=True)
df_final["date"] = pd.to_datetime(df_final["date"])

print(df_final.head())

# salva em csv
df_final.to_csv("precos/ram_prices.csv", index=False)