# README — Aula: Métodos de API (GET, POST, PUT, DELETE)

## Objetivo

Mostrar na prática:

• Como funcionam os principais métodos de API  
• Diferença entre leitura e escrita via API  
• Simular interações com serviços externos  

Ferramentas:

→ Python  
→ Requests  

---

## 1) Instalar Dependência

```bash
pip install requests
```

---

## 2) Método GET (Ler dados)

```python
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url)

print(response.json())
```

---

## 3) Método POST (Criar dados)

```python
novo_post = {
    "title": "Novo Post",
    "body": "Conteúdo do post",
    "userId": 1
}

response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=novo_post
)

print(response.json())
```

---

## 4) Método PUT (Atualizar dados)

```python
update_post = {
    "id": 1,
    "title": "Post Atualizado",
    "body": "Conteúdo atualizado",
    "userId": 1
}

response = requests.put(
    "https://jsonplaceholder.typicode.com/posts/1",
    json=update_post
)

print(response.json())
```

---

## 5) Método DELETE (Excluir dados)

```python
response = requests.delete(
    "https://jsonplaceholder.typicode.com/posts/1"
)

print(response.status_code)
```

---

## Observação

GET → leitura  
POST → criação  
PUT → atualização  
DELETE → remoção  

Esses métodos são base de integração entre sistemas.

---

## Estado Final

Interação completa com API.
