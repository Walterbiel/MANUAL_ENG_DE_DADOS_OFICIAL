# README — Aula: Validações com Pydantic e Python

## Objetivo

Mostrar na prática:

• Como validar dados antes de chegar no banco  
• Garantir tipos e regras de negócio  
• Evitar lixo entrando no pipeline  

Ferramentas:

→ Python  
→ Pydantic  

---

## 1) Instalar Dependência

```bash
pip install pydantic
```

---

## 2) Criar Modelo de Validação

```python
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Cliente(BaseModel):
    cliente_id: int
    nome: str
    idade: int = Field(gt=17)
    email: EmailStr
    saldo: Optional[float] = 0
```

---

## 3) Dados Válidos

```python
cliente_valido = Cliente(
    cliente_id=1,
    nome="Ana",
    idade=30,
    email="ana@email.com",
    saldo=1000
)

print(cliente_valido)
```

---

## 4) Dados Inválidos

Idade menor que 18:

```python
cliente_invalido = Cliente(
    cliente_id=2,
    nome="Carlos",
    idade=15,
    email="carlos@email.com"
)
```

---

## 5) Email Inválido

```python
cliente_email_errado = Cliente(
    cliente_id=3,
    nome="Fernanda",
    idade=25,
    email="email_errado"
)
```

---

## 6) Conversão Automática

```python
cliente_convertido = Cliente(
    cliente_id="4",
    nome="Lucas",
    idade="29",
    email="lucas@email.com"
)

print(cliente_convertido)
```

---

## Observação

Pydantic permite:

• Validar antes de salvar  
• Garantir consistência  
• Evitar falhas posteriores  

Funciona como uma “camada de qualidade” antes do banco.

---

## Estado Final

```python
print(cliente_valido.dict())
```
