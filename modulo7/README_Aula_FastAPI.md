# README — Aula: Criação de API com FastAPI

## Objetivo

Mostrar na prática:

• Como criar uma API simples  
• Expor dados via endpoint  
• Simular serviço para pipeline  

Ferramentas:

→ Python  
→ FastAPI  

---

## 1) Instalar Dependências

```bash
pip install fastapi uvicorn
```

---

## 2) Criar API

Arquivo: app.py

```python
from fastapi import FastAPI

app = FastAPI()

clientes = [
    {"cliente_id": 1, "nome": "Ana"},
    {"cliente_id": 2, "nome": "Carlos"}
]

@app.get("/clientes")
def listar_clientes():
    return clientes
```

---

## 3) Rodar API

```bash
uvicorn app:app --reload
```

---

## 4) Testar no Navegador

```
http://127.0.0.1:8000/clientes
```

---

## 5) Criar POST

```python
@app.post("/clientes")
def adicionar_cliente(cliente: dict):
    clientes.append(cliente)
    return {"status": "Cliente adicionado"}
```

---

## 6) Testar Docs

```
http://127.0.0.1:8000/docs
```

---

## Observação

FastAPI permite:

• Criar APIs rapidamente  
• Documentação automática  
• Integração com pipelines

---

## Estado Final

API funcional criada.
