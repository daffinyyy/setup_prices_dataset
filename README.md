# Estrutura do Projeto

```text
.
├── precos/
│   ├── historical-drive-deals-data/
│   ├── historical-gpu-deals-data/
│   ├── historical-monitor-deals-data/
│   ├── historical-ram-deals-data/
│   ├── drive_prices.csv
│   ├── gpu_prices.csv
│   ├── monitor_prices.csv
│   └── ram_prices.csv
│
├── montando_dataset.ipynb
├── script_date.py
├── script_formatar.py
└── script_renomear.py
```

## Descrição dos Diretórios e Arquivos

### `precos/`
Diretório contendo os datasets históricos de preços de componentes de hardware.

#### Subdiretórios
- `historical-drive-deals-data/`  
  Arquivos JSON históricos de preços de drives (HDDs e SSDs).

- `historical-gpu-deals-data/`  
  Arquivos JSON históricos de preços de placas de vídeo.

- `historical-monitor-deals-data/`  
  Arquivos JSON históricos de preços de monitores.

- `historical-ram-deals-data/`  
  Arquivos JSON históricos de preços de memórias RAM.

#### Arquivos CSV
- `drive_prices.csv`  
  Dataset consolidado de drives.

- `gpu_prices.csv`  
  Dataset consolidado de GPUs.

- `monitor_prices.csv`  
  Dataset consolidado de monitores.

- `ram_prices.csv`  
  Dataset consolidado de memórias RAM.

---

### `montando_dataset.ipynb`
Notebook principal utilizado para:
- limpeza dos dados;
- padronização;
- tratamento de valores inconsistentes;
- união dos datasets;
- construção do dataset final.

---

### `script_date.py`
Script responsável por adicionar uma coluna de data e adiconar o valor correspondente, e ainda unir datasets da mesma classe de produto.

---

### `script_formatar.py`
Script utilizado para formatar e identar arquivos JSON.

---

### `script_renomear.py`
Script responsável pela padronização dos nomes dos arquivos JSON históricos.