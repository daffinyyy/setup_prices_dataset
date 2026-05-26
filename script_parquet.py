import pandas as pd
import os

# pasta onde estão os csvs
PASTA = "precos"

# percorre todos os arquivos da pasta
for arquivo in os.listdir(PASTA):

    # verifica se é csv
    if arquivo.endswith(".csv"):

        caminho_csv = os.path.join(PASTA, arquivo)

        # nome do parquet
        nome_parquet = arquivo.replace(".csv", ".parquet")
        caminho_parquet = os.path.join(PASTA, nome_parquet)

        print(f"Convertendo: {arquivo}")

        # lê csv
        df = pd.read_csv(caminho_csv)

        # salva parquet
        df.to_parquet(
            caminho_parquet,
            index=False
        )

        print(f"Salvo: {nome_parquet}")

print("Conversão finalizada.")