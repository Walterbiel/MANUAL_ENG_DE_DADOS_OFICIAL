# README — Aula: Autenticações em API

## Objetivo

Mostrar na prática:

• Como proteger APIs  
• Autenticação simples com token  
• Controle de acesso a endpoints  

Ferramentas:

→ Python  
→ FastAPI  

---

## 1) Criar Token Simples

```python
TOKEN_VALIDO = "segredo123"
```

---

## 2) Criar API com Proteção

Arquivo: app.py

```python
from fastapi import FastAPI, Header, HTTPException

app = FastAPI()

TOKEN_VALIDO = "segredo123"

@app.get("/dados")
def acessar_dados(x_token: str = Header()):
    if x_token != TOKEN_VALIDO:
        raise HTTPException(status_code=401, detail="Token inválido")
    return {"dados": "Acesso permitido"}
```

---

## 3) Rodar API

```bash
uvicorn app:app --reload
```

---

## 4) Testar sem Token

```
http://127.0.0.1:8000/dados
```

Resposta:

401 Unauthorized

---

## 5) Testar com Token

Header:

```
x-token: segredo123
```

Agora:

```
http://127.0.0.1:8000/dados
```

Resposta:

Acesso permitido

---

## Observação

Autenticação protege:

• Dados  
• Serviços  
• Integrações  

No mundo real:

OAuth  
JWT  
API Keys  

---

## Estado Final

API protegida por autenticação.
