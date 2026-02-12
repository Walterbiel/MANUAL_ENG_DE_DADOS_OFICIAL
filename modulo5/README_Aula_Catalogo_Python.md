# README — Aula: Catálogo de Dados com Python

## Objetivo

Mostrar na prática:

• Como criar um catálogo leve usando Python  
• Documentar estrutura de dados  
• Definir regras de qualidade  
• Criar um “contrato” de dados  

Ferramentas:

→ Pydantic (estrutura e semântica)  
→ Great Expectations (qualidade)

---

## 1) Instalar Dependências

```bash
pip install pydantic great_expectations pandas
```

---

# PARTE 1 — Catálogo Estrutural com Pydantic

## Criar Modelo de Dados

```python
from pydantic import BaseModel

class Clientes(BaseModel):
    cliente_id: int
    nome: str
    email: str
```

Aqui você está criando:

• estrutura  
• documentação  
• contrato de dados  

---

## Testar Estrutura

```python
cliente = Clientes(
    cliente_id=1,
    nome="Ana",
    email="ana@email.com"
)

print(cliente)
```

---

# PARTE 2 — Catálogo de Qualidade com Great Expectations

## Criar Dataset

```python
import pandas as pd

df = pd.DataFrame({
    "cliente_id":[1,2,3],
    "email":["a@email.com","b@email.com","c@email.com"]
})
```

---

## Criar Contexto

```python
import great_expectations as gx

context = gx.get_context()
validator = context.sources.pandas_default.read_dataframe(df)
```

---

## Criar Regras de Qualidade

```python
validator.expect_column_values_to_not_be_null("email")
validator.expect_column_values_to_be_unique("cliente_id")
```

---

## Validar

```python
validator.validate()
```

---

## O que isso cria?

Você passa a ter:

• documentação de estrutura  
• regras de qualidade  
• contrato de dados  

Isso funciona como um mini catálogo.

---

## Equivalente Corporativo

Pydantic → contrato de dados  
Great Expectations → qualidade  

Ferramentas enterprise que fazem isso em escala:

DataHub  
OpenMetadata  
Collibra  

---

## Estado Final

Estrutura documentada + regras de qualidade aplicadas via código.
