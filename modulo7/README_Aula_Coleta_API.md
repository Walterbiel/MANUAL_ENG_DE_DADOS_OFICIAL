# README — Aula: Coletar Dados de API

## Objetivo

Mostrar na prática:

• Como consumir uma API  
• Como transformar resposta em dados utilizáveis  
• Como preparar dados para pipelines  

Ferramentas:

→ Python  
→ Requests  
→ Pandas  

---

## 1) Instalar Dependências

```bash
pip install requests pandas
```

---

## 2) Fazer Requisição

```python
import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)
dados = response.json()

print(dados)
```

---

## 3) Converter para DataFrame

```python
import pandas as pd

df = pd.DataFrame(dados)
print(df.head())
```

---

## 4) Selecionar Campos

```python
df = df[["id","name","email"]]
print(df)
```

---

## 5) Salvar Resultado

```python
df.to_csv("usuarios_api.csv", index=False)
```

---

## Observação

APIs são fontes comuns de dados:

• SaaS  
• Sistemas internos  
• Plataformas externas  

São porta de entrada de muitos pipelines.

---

## Estado Final

Dados coletados de API e estruturados em tabela.
