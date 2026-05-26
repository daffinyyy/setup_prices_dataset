import os
import json

# pasta com os jsons
pasta = "precos\historical-ram-deals-data"

for arquivo in os.listdir(pasta):

    if arquivo.endswith(".json"):

        caminho = os.path.join(pasta, arquivo)

        # lê o json
        with open(caminho, "r", encoding="utf-8") as f:
            dados = json.load(f)

        # sobrescreve já formatado
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(
                dados,
                f,
                indent=4,          # identação
                ensure_ascii=False # mantém acentos
            )

        print(f"Formatado: {arquivo}")