# README — Aula: Comparação Leitura e Escrita de Arquivos

## Objetivo

Mostrar na prática:

• Diferença de performance entre formatos  
• Impacto na leitura e escrita  
• Como formato influencia pipelines de dados  

Ferramentas:

→ Python  
→ Pandas  

---

## 1) Instalar Dependências

```bash
pip install pandas pyarrow
```

---

## 2) Criar Dataset

```python
import pandas as pd

df = pd.DataFrame({
    "id": range(1,10001),
    "nome": ["Cliente"]*10000,
    "valor": [100.0]*10000
})
```

---

## 3) Escrita em CSV

```python
import time

inicio = time.time()
df.to_csv("dados.csv", index=False)
fim = time.time()

print("Tempo escrita CSV:", fim - inicio)
```

---

## 4) Escrita em Parquet

```python
inicio = time.time()
df.to_parquet("dados.parquet")
fim = time.time()

print("Tempo escrita Parquet:", fim - inicio)
```

---

## 5) Leitura CSV

```python
inicio = time.time()
df_csv = pd.read_csv("dados.csv")
fim = time.time()

print("Tempo leitura CSV:", fim - inicio)
```

---

## 6) Leitura Parquet

```python
inicio = time.time()
df_parquet = pd.read_parquet("dados.parquet")
fim = time.time()

print("Tempo leitura Parquet:", fim - inicio)
```

---

## Observação

CSV:

• simples  
• maior tamanho  
• leitura mais lenta  

Parquet:

• colunar  
• comprimido  
• leitura mais rápida  

---

## Estado Final

Comparação prática entre formatos.
