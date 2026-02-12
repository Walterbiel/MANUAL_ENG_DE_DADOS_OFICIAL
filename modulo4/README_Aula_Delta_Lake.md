# README — Aula: Delta Lake

## Objetivo

Mostrar na prática:

• Problemas do Data Lake tradicional  
• Como o Delta Lake resolve inconsistências  
• ACID em arquivos  
• Versionamento de dados (time travel)

Ferramentas:

→ Python  
→ Delta Lake (local com PySpark)

---

## 1) Instalar Dependências

```bash
pip install pyspark delta-spark
```

---

## 2) Iniciar Spark com Delta

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder     .appName("DeltaLakeDemo")     .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")     .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")     .getOrCreate()
```

---

## 3) Criar DataFrame

```python
data = [
    (1, "Ana", "São Paulo"),
    (2, "Carlos", "Rio de Janeiro"),
    (3, "Fernanda", "Curitiba")
]

df = spark.createDataFrame(data, ["id", "nome", "cidade"])
df.show()
```

---

## 4) Salvar como Delta

```python
df.write.format("delta").save("delta/clientes")
```

---

## 5) Ler Dados

```python
df_delta = spark.read.format("delta").load("delta/clientes")
df_delta.show()
```

---

## 6) Atualizar Dados

```python
from delta.tables import DeltaTable

delta_table = DeltaTable.forPath(spark, "delta/clientes")

delta_table.update(
    condition = "id = 1",
    set = { "cidade": "'Campinas'" }
)
```

---

## 7) Ver Histórico

```python
delta_table.history().show()
```

---

## 8) Time Travel (voltar no tempo)

```python
df_old = spark.read.format("delta")     .option("versionAsOf", 0)     .load("delta/clientes")

df_old.show()
```

---

## Observação

Delta Lake adiciona:

• ACID  
• Versionamento  
• Atualizações seguras  
• Time Travel  

Tudo sobre arquivos.

---

## Estado Final

```python
spark.read.format("delta").load("delta/clientes").show()
```
