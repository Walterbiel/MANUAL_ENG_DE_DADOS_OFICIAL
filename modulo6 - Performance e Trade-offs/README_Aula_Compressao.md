# README — Aula: Compressão

## Objetivo

Mostrar na prática:

• Redução de espaço  
• Impacto na leitura e escrita  
• Compressão em nível de tabela

Ferramenta:

→ SQL Server

---

## 1) Criar Tabela

```sql
CREATE TABLE vendas_compressao (
    id INT,
    cliente VARCHAR(100),
    valor DECIMAL(10,2)
);
```

---

## 2) Inserir Dados

```sql
INSERT INTO vendas_compressao VALUES
(1,'Ana',5000),
(2,'Carlos',100),
(3,'Fernanda',300);
```

---

## 3) Ver Espaço Atual

```sql
EXEC sp_spaceused 'vendas_compressao';
```

---

## 4) Aplicar Compressão

```sql
ALTER TABLE vendas_compressao
REBUILD PARTITION = ALL
WITH (DATA_COMPRESSION = ROW);
```

---

## 5) Verificar Novo Espaço

```sql
EXEC sp_spaceused 'vendas_compressao';
```

---

## Tipos de Compressão

ROW → compressão básica  
PAGE → compressão mais agressiva

Exemplo PAGE:

```sql
ALTER TABLE vendas_compressao
REBUILD PARTITION = ALL
WITH (DATA_COMPRESSION = PAGE);
```

---

## Observação

Compressão:

• reduz armazenamento  
• pode melhorar leitura  
• aumenta custo de escrita

---

## Estado Final

```sql
SELECT * FROM vendas_compressao;
```
