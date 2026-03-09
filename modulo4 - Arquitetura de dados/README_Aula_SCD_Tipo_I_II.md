# README — Aula: SCD Tipo I e Tipo II

## Objetivo

Mostrar na prática:

• Como tratar mudanças em dimensões  
• Diferença entre sobrescrever vs versionar  
• Quando usar SCD Tipo I vs Tipo II  

Ferramenta:

→ SQL Server

---

## 1) Criar Tabela Dimensão (Inicial)

```sql
CREATE TABLE dim_cliente (
    cliente_id INT PRIMARY KEY,
    nome VARCHAR(100),
    cidade VARCHAR(100)
);
```

---

## 2) Inserir Dados Iniciais

```sql
INSERT INTO dim_cliente VALUES
(1,'Ana','São Paulo'),
(2,'Carlos','Rio de Janeiro');
```

---

## 3) Verificar Estado Inicial

```sql
SELECT * FROM dim_cliente;
```

---

# SCD TIPO I (Sobrescreve)

## Cenário

Cliente mudou de cidade.

---

## Atualização Tipo I

Sobrescreve o valor antigo.

```sql
UPDATE dim_cliente
SET cidade = 'Campinas'
WHERE cliente_id = 1;
```

---

## Resultado

```sql
SELECT * FROM dim_cliente;
```

Cidade antiga foi perdida.

---

# SCD TIPO II (Versionamento)

## Criar Nova Estrutura

```sql
CREATE TABLE dim_cliente_scd2 (
    cliente_id INT,
    nome VARCHAR(100),
    cidade VARCHAR(100),
    data_inicio DATE,
    data_fim DATE,
    ativo BIT
);
```

---

## Inserir Estado Inicial

```sql
INSERT INTO dim_cliente_scd2 VALUES
(1,'Ana','São Paulo','2024-01-01',NULL,1);
```

---

## Mudança de Cidade

Passo 1: Encerrar versão antiga

```sql
UPDATE dim_cliente_scd2
SET data_fim = GETDATE(),
    ativo = 0
WHERE cliente_id = 1
AND ativo = 1;
```

---

Passo 2: Inserir nova versão

```sql
INSERT INTO dim_cliente_scd2 VALUES
(1,'Ana','Campinas',GETDATE(),NULL,1);
```

---

## Verificar Histórico

```sql
SELECT * FROM dim_cliente_scd2;
```

Agora temos histórico.

---

## Observação

Tipo I → Simples, sem histórico  
Tipo II → Mantém histórico completo  

---

## Estado Final

```sql
SELECT * FROM dim_cliente_scd2;
```
