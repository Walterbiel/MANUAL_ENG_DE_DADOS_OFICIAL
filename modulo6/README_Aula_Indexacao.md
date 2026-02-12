# README — Aula: Indexação

## Objetivo

Mostrar na prática:

• Como acelerar consultas  
• Diferença entre tabela com e sem índice  
• Impacto na leitura de dados  

Ferramenta:

→ SQL Server

---

## 1) Criar Tabela sem Índice

```sql
CREATE TABLE vendas_index (
    id INT,
    cliente VARCHAR(100),
    valor DECIMAL(10,2)
);
```

---

## 2) Inserir Dados

```sql
INSERT INTO vendas_index VALUES
(1,'Ana',5000),
(2,'Carlos',100),
(3,'Fernanda',300);
```

---

## 3) Consulta sem Índice

```sql
SELECT * FROM vendas_index
WHERE cliente = 'Carlos';
```

---

## 4) Criar Índice

```sql
CREATE INDEX idx_cliente
ON vendas_index(cliente);
```

---

## 5) Consulta com Índice

```sql
SELECT * FROM vendas_index
WHERE cliente = 'Carlos';
```

---

## 6) Índice Clustered

```sql
CREATE CLUSTERED INDEX idx_id
ON vendas_index(id);
```

---

## Observação

Índice funciona como:

→ Índice de livro

Permite encontrar dados mais rápido sem ler tudo.

---

## Estado Final

```sql
SELECT * FROM vendas_index;
```
