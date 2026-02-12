# README — Aula: Replicação e Backup

## Objetivo

Mostrar na prática:

• Como proteger dados contra perda  
• Como criar backups  
• Como restaurar dados  
• Conceito de replicação (alta disponibilidade)

Ferramenta:

→ SQL Server

---

## 1) Criar Base de Teste

```sql
CREATE DATABASE aula_backup;
GO

USE aula_backup;
GO
```

---

## 2) Criar Tabela

```sql
CREATE TABLE vendas (
    id INT PRIMARY KEY,
    cliente VARCHAR(100),
    valor DECIMAL(10,2)
);
```

---

## 3) Inserir Dados

```sql
INSERT INTO vendas VALUES
(1,'Ana',5000),
(2,'Carlos',100),
(3,'Fernanda',300);
```

---

## 4) Verificar Dados

```sql
SELECT * FROM vendas;
```

---

## 5) Backup do Banco

Cria um backup completo do banco.

```sql
BACKUP DATABASE aula_backup
TO DISK = 'C:\backup\aula_backup.bak'
WITH FORMAT,
MEDIANAME = 'SQLServerBackups',
NAME = 'Full Backup Aula Backup';
```

---

## 6) Simular Perda de Dados

```sql
DELETE FROM vendas;
```

Validar:

```sql
SELECT * FROM vendas;
```

---

## 7) Restaurar Backup

```sql
USE master;
GO

RESTORE DATABASE aula_backup
FROM DISK = 'C:\backup\aula_backup.bak'
WITH REPLACE;
```

---

## 8) Validar Recuperação

```sql
USE aula_backup;
GO

SELECT * FROM vendas;
```

---

## 9) Conceito de Replicação (Simulação)

Replicação mantém uma cópia do banco em outro local.

Simulação simples:

Criar banco secundário:

```sql
CREATE DATABASE aula_backup_replica;
GO
```

Copiar dados:

```sql
SELECT * INTO aula_backup_replica.dbo.vendas
FROM aula_backup.dbo.vendas;
```

---

## 10) Validar Replica

```sql
SELECT * FROM aula_backup_replica.dbo.vendas;
```

---

## Observação

Backup → recuperação após falha  
Replicação → continuidade sem parar o sistema  

Ambos são pilares de confiabilidade em arquitetura de dados.
