# README — Aula 6: OLTP vs OLAP e Normalização

## Objetivo

Mostrar na prática:

• Diferença entre sistemas transacionais e analíticos  
• Como a normalização funciona  
• Como o modelo muda quando o objetivo é análise  

Ferramenta:

→ SQL Server

---

## Criar Base OLTP (Transacional)

```sql
-- Tabela de clientes
CREATE TABLE clientes_oltp (
    cliente_id INT PRIMARY KEY,
    nome VARCHAR(100)
);

-- Tabela de produtos
CREATE TABLE produtos_oltp (
    produto_id INT PRIMARY KEY,
    nome VARCHAR(100),
    preco DECIMAL(10,2)
);

-- Tabela de pedidos (relacionando cliente e produto)
CREATE TABLE pedidos_oltp (
    pedido_id INT PRIMARY KEY,
    cliente_id INT,
    produto_id INT,
    quantidade INT,
    FOREIGN KEY (cliente_id) REFERENCES clientes_oltp(cliente_id),
    FOREIGN KEY (produto_id) REFERENCES produtos_oltp(produto_id)
);
```

---

## Inserir Dados OLTP

```sql
-- Clientes
INSERT INTO clientes_oltp VALUES
(1,'Ana'),
(2,'Carlos');

-- Produtos
INSERT INTO produtos_oltp VALUES
(1,'Notebook',5000),
(2,'Mouse',100);

-- Pedidos
INSERT INTO pedidos_oltp VALUES
(1,1,1,1),
(2,2,2,3);
```

---

## Consulta OLTP

```sql
-- Consulta normalizada exige JOIN
SELECT c.nome, p.nome, pe.quantidade
FROM pedidos_oltp pe
JOIN clientes_oltp c ON pe.cliente_id = c.cliente_id
JOIN produtos_oltp p ON pe.produto_id = p.produto_id;
```

---

## Modelo OLAP (Desnormalizado)

```sql
-- Tabela única para análise
CREATE TABLE vendas_olap (
    cliente_nome VARCHAR(100),
    produto_nome VARCHAR(100),
    quantidade INT,
    preco DECIMAL(10,2)
);
```

---

## Inserir Dados OLAP

```sql
INSERT INTO vendas_olap VALUES
('Ana','Notebook',1,5000),
('Carlos','Mouse',3,100);
```

---

## Consulta OLAP

```sql
-- Consulta direta sem JOIN
SELECT cliente_nome,
       SUM(quantidade * preco) AS total_vendas
FROM vendas_olap
GROUP BY cliente_nome;
```

---

## Observação

OLTP → Normalizado → foco em operação  
OLAP → Desnormalizado → foco em análise

---

## Estado Final

```sql
SELECT * FROM vendas_olap;
```
