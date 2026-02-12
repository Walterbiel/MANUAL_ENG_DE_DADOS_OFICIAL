# README — Aula: Particionamento

## Objetivo

Mostrar na prática:

• Como melhorar performance  
• Como dividir grandes volumes de dados  
• Como acelerar consultas  

Ferramenta:

→ SQL Server

---

## 1) Criar Tabela sem Particionamento

```sql
CREATE TABLE vendas_sem_particao (
    id INT,
    data_venda DATE,
    valor DECIMAL(10,2)
);
```

---

## 2) Inserir Dados

```sql
INSERT INTO vendas_sem_particao VALUES
(1,'2024-01-01',500),
(2,'2024-02-01',300),
(3,'2024-03-01',800);
```

---

## 3) Consulta Tradicional

```sql
SELECT * FROM vendas_sem_particao
WHERE data_venda = '2024-02-01';
```

---

## 4) Criar Função de Partição

```sql
CREATE PARTITION FUNCTION pf_vendas (DATE)
AS RANGE LEFT FOR VALUES ('2024-02-01');
```

---

## 5) Criar Esquema de Partição

```sql
CREATE PARTITION SCHEME ps_vendas
AS PARTITION pf_vendas
ALL TO ([PRIMARY]);
```

---

## 6) Criar Tabela Particionada

```sql
CREATE TABLE vendas_particionada (
    id INT,
    data_venda DATE,
    valor DECIMAL(10,2)
)
ON ps_vendas(data_venda);
```

---

## 7) Inserir Dados

```sql
INSERT INTO vendas_particionada VALUES
(1,'2024-01-01',500),
(2,'2024-02-01',300),
(3,'2024-03-01',800);
```

---

## 8) Consulta Particionada

```sql
SELECT * FROM vendas_particionada
WHERE data_venda = '2024-02-01';
```

---

## Observação

Particionamento permite:

• Reduzir leitura desnecessária  
• Melhorar performance  
• Escalar consultas

---

## Estado Final

```sql
SELECT * FROM vendas_particionada;
```
