# README — Aula 5: Data Lake e Formatos de Arquivo

## Objetivo

Mostrar na prática:

• O que é um Data Lake  
• Diferença entre dados estruturados e semi-estruturados  
• Impacto do formato de arquivo na leitura e escrita  

Ferramentas utilizadas:

→ Arquivos locais simulando Data Lake  
→ Python (opcional se for demonstrar leitura)

---

## Estrutura do Data Lake (Simulação)

Crie uma pasta:

```bash
mkdir data_lake
cd data_lake
```

---

## Dados em CSV (Estruturado)

```csv
id,nome,cidade
1,Ana,São Paulo
2,Carlos,Rio de Janeiro
3,Fernanda,Curitiba
```

Salvar como:

clientes.csv

---

## Dados em JSON (Semi-estruturado)

```json
[
    {"id":1,"nome":"Ana","cidade":"São Paulo"},
    {"id":2,"nome":"Carlos","cidade":"Rio de Janeiro"},
    {"id":3,"nome":"Fernanda","cidade":"Curitiba"}
]
```

Salvar como:

clientes.json

---

## Dados em Parquet (Colunar)

Se quiser gerar com Python:

```python
import pandas as pd

df = pd.DataFrame({
    "id":[1,2,3],
    "nome":["Ana","Carlos","Fernanda"],
    "cidade":["São Paulo","Rio de Janeiro","Curitiba"]
})

df.to_parquet("clientes.parquet")
```

---

## Comparação de Leitura

### CSV

```python
pd.read_csv("clientes.csv")
```

---

### JSON

```python
pd.read_json("clientes.json")
```

---

### Parquet

```python
pd.read_parquet("clientes.parquet")
```

---

## Observação Importante

CSV → simples, mas pesado  
JSON → flexível, mas menos performático  
Parquet → colunar, otimizado para análise

---

## Estado Final

Arquivos dentro do Data Lake:

```
clientes.csv
clientes.json
clientes.parquet
```
