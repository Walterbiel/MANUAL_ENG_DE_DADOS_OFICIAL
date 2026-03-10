# README — Aula: JSON

## Objetivo

Mostrar na prática:

• O que é JSON  
• Como armazenar dados semi-estruturados  
• Como ler e escrever JSON  
• Diferença para dados tabulares  

Ferramentas:

→ Python  
→ Pandas  

---

## 1) Criar Estrutura JSON

```python
import json

cliente = {
    "cliente_id": 1,
    "nome": "Ana",
    "cidade": "São Paulo",
    "compras": [
        {"produto": "Notebook", "valor": 5000},
        {"produto": "Mouse", "valor": 100}
    ]
}
```

---

## 2) Salvar em Arquivo JSON

```python
with open("cliente.json", "w") as f:
    json.dump(cliente, f, indent=4)
```

---

## 3) Ler JSON

```python
with open("cliente.json", "r") as f:
    dados = json.load(f)

print(dados)
```

---

## 4) JSON para DataFrame

```python
import pandas as pd

df = pd.json_normalize(dados, "compras", ["cliente_id", "nome"])
print(df)
```

---

## 5) Converter DataFrame para JSON

```python
df.to_json("compras.json", orient="records", indent=4)
```

---

## Observação

JSON permite:

• Estruturas aninhadas  
• Flexibilidade  
• Dados semi-estruturados  

É muito usado em:

APIs  
Streaming  
Logs  

---

## Estado Final

Arquivo JSON criado e convertido para tabela.
