# README --- Aula 6: OLTP vs OLAP e Normalização

## 🎯 Objetivo

Mostrar na prática:

-   Diferença entre sistemas transacionais (OLTP) e analíticos (OLAP)\
-   Como funciona a normalização\
-   Como o OLAP nasce a partir do OLTP\
-   Impacto de JOIN vs tabela desnormalizada

Ferramenta utilizada:

→ SQL Server

------------------------------------------------------------------------

# 1️⃣ Criar Base OLTP (Transacional e Normalizada)

``` sql
-- Clientes
CREATE TABLE clientes_oltp (
    cliente_id INT PRIMARY KEY,
    nome VARCHAR(100)
);

-- Produtos
CREATE TABLE produtos_oltp (
    produto_id INT PRIMARY KEY,
    nome VARCHAR(100),
    preco DECIMAL(10,2)
);

-- Pedidos (tabela transacional)
CREATE TABLE pedidos_oltp (
    pedido_id INT PRIMARY KEY,
    cliente_id INT,
    produto_id INT,
    quantidade INT,
    data_pedido DATE,
    FOREIGN KEY (cliente_id) REFERENCES clientes_oltp(cliente_id),
    FOREIGN KEY (produto_id) REFERENCES produtos_oltp(produto_id)
);
```

------------------------------------------------------------------------

# 2️⃣ Inserir Dados no OLTP

## Inserindo Clientes

``` sql
INSERT INTO clientes_oltp VALUES
(1,'Ana'),
(2,'Carlos'),
(3,'Fernanda'),
(4,'Lucas'),
(5,'Mariana');
```

## Inserindo Produtos

``` sql
INSERT INTO produtos_oltp VALUES
(1,'Notebook',5000),
(2,'Mouse',100),
(3,'Teclado',200),
(4,'Monitor',1200),
(5,'Headset',350);
```

------------------------------------------------------------------------

# 3️⃣ Gerando 100+ Pedidos no OLTP

``` sql
WITH numeros AS (
    SELECT TOP 120 
        ROW_NUMBER() OVER (ORDER BY (SELECT NULL)) AS n
    FROM sys.objects
)
INSERT INTO pedidos_oltp (pedido_id, cliente_id, produto_id, quantidade, data_pedido)
SELECT 
    n,
    (n % 5) + 1,
    (n % 5) + 1,
    (n % 4) + 1,
    DATEADD(DAY, -n, GETDATE())
FROM numeros;
```

------------------------------------------------------------------------

# 4️⃣ Consulta no OLTP (Modelo Normalizado)

``` sql
SELECT 
    c.nome,
    SUM(pe.quantidade * p.preco) AS total_vendas
FROM pedidos_oltp pe
JOIN clientes_oltp c ON pe.cliente_id = c.cliente_id
JOIN produtos_oltp p ON pe.produto_id = p.produto_id
GROUP BY c.nome;
```

------------------------------------------------------------------------

# 5️⃣ Criando o OLAP a partir do OLTP

``` sql
CREATE TABLE vendas_olap (
    pedido_id INT,
    data_pedido DATE,
    cliente_nome VARCHAR(100),
    produto_nome VARCHAR(100),
    quantidade INT,
    preco DECIMAL(10,2),
    valor_total DECIMAL(12,2)
);
```

------------------------------------------------------------------------

# 6️⃣ Populando o OLAP com Dados do OLTP

``` sql
INSERT INTO vendas_olap
SELECT
    pe.pedido_id,
    pe.data_pedido,
    c.nome,
    p.nome,
    pe.quantidade,
    p.preco,
    pe.quantidade * p.preco AS valor_total
FROM pedidos_oltp pe
JOIN clientes_oltp c ON pe.cliente_id = c.cliente_id
JOIN produtos_oltp p ON pe.produto_id = p.produto_id;
```

------------------------------------------------------------------------

# 7️⃣ Consulta no OLAP (Sem JOIN)

``` sql
SELECT 
    cliente_nome,
    SUM(valor_total) AS total_vendas
FROM vendas_olap
GROUP BY cliente_nome;
```

------------------------------------------------------------------------

## Conclusão

OLTP → Normalizado → Operação\
OLAP → Desnormalizado → Análise

O OLAP nasce do OLTP através de um processo de transformação (ETL/ELT).
