# README — Aula 2: Bancos Relacionais e CRUD

## PostgreSQL (apenas visual)

```sql
CREATE TABLE clientes_pg (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(100),
    data_cadastro DATE
);
```

```sql
INSERT INTO clientes_pg (nome, email, data_cadastro)
VALUES
('Maria Silva','maria@email.com','2026-01-01'),
('João Pedro','joao@email.com','2026-01-02');
```

---

## SQL Server

### Criar Database

```sql
CREATE DATABASE aula_crud;
GO

USE aula_crud;
GO
```

---

### Criar Tabela

```sql
CREATE TABLE clientes (
    id INT PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(100),
    cidade VARCHAR(50),
    data_cadastro DATE
);
```

---

### INSERT (Create)

```sql
INSERT INTO clientes (id, nome, email, cidade, data_cadastro)
VALUES
(1, 'Ana Souza', 'ana@email.com', 'São Paulo', '2026-01-10'),
(2, 'Carlos Lima', 'carlos@email.com', 'Rio de Janeiro', '2026-01-11'),
(3, 'Fernanda Alves', 'fernanda@email.com', 'Curitiba', '2026-01-12');
```

---

### SELECT (Read)

```sql
SELECT * FROM clientes;
```

---

### UPDATE

```sql
UPDATE clientes
SET cidade = 'Campinas'
WHERE id = 1;
```

Validação:

```sql
SELECT * FROM clientes WHERE id = 1;
```

---

### DELETE

```sql
DELETE FROM clientes
WHERE id = 2;
```

Validação:

```sql
SELECT * FROM clientes;
```

---

### Demonstração Extra

```sql
INSERT INTO clientes (id, nome, email, cidade, data_cadastro)
VALUES (1, 'Duplicado', 'dup@email.com', 'SP', '2026-01-13');
```

```sql
UPDATE clientes
SET cidade = 'Brasil';
```

---

### Estado Final

```sql
SELECT * FROM clientes;
```
