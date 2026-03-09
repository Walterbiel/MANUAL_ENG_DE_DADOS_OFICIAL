# README — Aula: Validações e Constraints em SQL

## Objetivo

Mostrar na prática:

• Como garantir qualidade dos dados no próprio banco  
• Tipos de constraints  
• Como evitar dados inválidos antes mesmo de chegar no pipeline  

Ferramenta:

→ SQL Server

---

## 1) Criar Tabela Base

```sql
CREATE TABLE clientes_validacao (
    cliente_id INT PRIMARY KEY,
    nome VARCHAR(100),
    idade INT,
    email VARCHAR(100),
    saldo DECIMAL(10,2)
);
```

---

## 2) PRIMARY KEY

Garante unicidade.

```sql
INSERT INTO clientes_validacao VALUES
(1,'Ana',30,'ana@email.com',1000);
```

Erro esperado:

```sql
INSERT INTO clientes_validacao VALUES
(1,'Carlos',25,'carlos@email.com',500);
```

---

## 3) NOT NULL

Evita campos obrigatórios vazios.

```sql
ALTER TABLE clientes_validacao
ALTER COLUMN nome VARCHAR(100) NOT NULL;
```

Teste:

```sql
INSERT INTO clientes_validacao (cliente_id, idade, email, saldo)
VALUES (2,25,'teste@email.com',200);
```

---

## 4) UNIQUE

Evita duplicidade (ex: email)

```sql
ALTER TABLE clientes_validacao
ADD CONSTRAINT unique_email UNIQUE (email);
```

Teste:

```sql
INSERT INTO clientes_validacao VALUES
(3,'Fernanda',28,'ana@email.com',300);
```

---

## 5) CHECK

Impõe regras de negócio.

```sql
ALTER TABLE clientes_validacao
ADD CONSTRAINT check_idade CHECK (idade >= 18);
```

Teste:

```sql
INSERT INTO clientes_validacao VALUES
(4,'Lucas',15,'lucas@email.com',100);
```

---

## 6) DEFAULT

Define valor padrão.

```sql
ALTER TABLE clientes_validacao
ADD CONSTRAINT default_saldo DEFAULT 0 FOR saldo;
```

Teste:

```sql
INSERT INTO clientes_validacao (cliente_id,nome,idade,email)
VALUES (5,'Mariana',29,'mariana@email.com');
```

---

## 7) FOREIGN KEY

Relacionamento entre tabelas.

Criar tabela pedidos:

```sql
CREATE TABLE pedidos_validacao (
    pedido_id INT PRIMARY KEY,
    cliente_id INT,
    valor DECIMAL(10,2),
    FOREIGN KEY (cliente_id) REFERENCES clientes_validacao(cliente_id)
);
```

Teste:

```sql
INSERT INTO pedidos_validacao VALUES
(1,99,500);
```

---

## Observação

Constraints evitam:

• Dados inválidos  
• Duplicidade  
• Quebra de regra de negócio  

São a primeira linha de defesa da qualidade de dados.

---

## Estado Final

```sql
SELECT * FROM clientes_validacao;
```
