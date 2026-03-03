# README — Aula 4: NoSQL

## Objetivo

Mostrar na prática:

• Diferença entre modelo relacional e NoSQL  
• Estrutura flexível (schema-less)  
• Inserção e consulta de documentos  

Ferramenta utilizada:

→ MongoDB

---

## Criar Database

```javascript
use aula_nosql
```

---

## Criar Collection

**Contexto:** diferente do SQL, não precisamos definir estrutura antes.

```javascript
db.createCollection("clientes")
```

---

## Inserir Documento

**Equivalente ao INSERT no SQL**

```javascript
db.clientes.insertOne({
    id: 1,
    nome: "Ana Souza",
    email: "ana@email.com",
    cidade: "São Paulo",
    data_cadastro: "2026-01-10"
})
```

---

## Inserir Múltiplos Documentos

```javascript
db.clientes.insertMany([
    {
        id: 2,
        nome: "Carlos Lima",
        email: "carlos@email.com",
        cidade: "Rio de Janeiro"
    },
    {
        id: 3,
        nome: "Fernanda Alves",
        email: "fernanda@email.com",
        cidade: "Curitiba",
        preferencias: ["email", "sms"]
    }
])
```

---

## Consultar Dados

**Equivalente ao SELECT**

```javascript
db.clientes.find()
```

---

## Filtro (WHERE)

```javascript
db.clientes.find({ cidade: "São Paulo" })
```

---

## Atualizar Documento

**Equivalente ao UPDATE**

```javascript
db.clientes.updateOne(
    { id: 1 },
    { $set: { cidade: "Campinas" } }
)
```

---

## Deletar Documento

**Equivalente ao DELETE**

```javascript
db.clientes.deleteOne({ id: 2 })
```

---

## Inserindo Estrutura Diferente

**Contexto:** NoSQL permite flexibilidade estrutural.

```javascript
db.clientes.insertOne({
    id: 4,
    nome: "Lucas",
    endereco: {
        rua: "Av Central",
        numero: 100
    },
    interesses: ["dados", "tecnologia"]
})
```

---

## Estado Final

```javascript
db.clientes.find()
```
