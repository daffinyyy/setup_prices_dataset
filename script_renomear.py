import os
import re

# pasta onde estão os arquivos
pasta = "precos\historical-ram-deals-data"

for nome_antigo in os.listdir(pasta):

    # verifica se é json
    if nome_antigo.endswith(".json"):

        # procura a data no nome
        match = re.search(r"\d{4}-\d{2}-\d{2}", nome_antigo)

        if match:
            data = match.group()
            nome_novo = f"{data}.json"

            caminho_antigo = os.path.join(pasta, nome_antigo)
            caminho_novo = os.path.join(pasta, nome_novo)

            os.rename(caminho_antigo, caminho_novo)

            print(f"{nome_antigo} -> {nome_novo}")