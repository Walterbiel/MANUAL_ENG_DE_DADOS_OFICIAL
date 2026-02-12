# README — Aula 7: Pipelines Batch

## Objetivo

Mostrar na prática:

• O que é um pipeline batch  
• Como dados são processados em lote  
• Etapas básicas: Extração → Transformação → Carga  

Ferramentas:

→ Python  
→ CSV  
→ SQL Server

---

## Etapa 1 — Extração

**Contexto:** simular dados vindo de um sistema externo.

Arquivo: vendas_raw.csv

```csv
id_venda,cliente,produto,valor
1,Ana,Notebook,5000
2,Carlos,Mouse,100
3,Ana,Teclado,300
```

---

## Etapa 2 — Transformação

```python
import pandas as pd

# Lê dados brutos
df = pd.read_csv("vendas_raw.csv")

# Exemplo de transformação
df["valor_com_imposto"] = df["valor"] * 1.1

# Agrupamento (ex: total por cliente)
df_agg = df.groupby("cliente", as_index=False)["valor_com_imposto"].sum()

print(df_agg)
```

---

## Etapa 3 — Carga no Banco

```python
import pyodbc

conn = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=localhost;"
    "DATABASE=aula_crud;"
    "Trusted_Connection=yes;"
)

cursor = conn.cursor()

# Cria tabela destino
cursor.execute("""
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='vendas_batch')
CREATE TABLE vendas_batch (
    cliente VARCHAR(100),
    total_valor DECIMAL(10,2)
)
""")

conn.commit()

# Insere dados transformados
for _, row in df_agg.iterrows():
    cursor.execute("""
    INSERT INTO vendas_batch (cliente, total_valor)
    VALUES (?, ?)
    """, row["cliente"], row["valor_com_imposto"])

conn.commit()
```

---

## Validação

```sql
SELECT * FROM vendas_batch;
```

---

## Observação

Batch = processamento em blocos

Exemplos reais:

• Processamento diário de vendas  
• Fechamento financeiro  
• Consolidação de relatórios  

---

## Estado Final

```sql
SELECT * FROM vendas_batch;
```
