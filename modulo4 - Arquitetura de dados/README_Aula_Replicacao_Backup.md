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
# Aula — Replicação no PostgreSQL com Docker

## Objetivo

Mostrar na prática:

• O que é replicação no PostgreSQL  
• Como subir um banco primário e uma réplica com Docker  
• Como validar replicação em tempo quase real  
• Diferença entre backup e replicação  

---

# Conceito

No PostgreSQL, a replicação física por **Streaming Replication** mantém um servidor **standby** sincronizado com um servidor **primary**.

O mecanismo funciona através dos **WAL (Write Ahead Logs)**.

Fluxo simplificado:

Aplicação → PostgreSQL Primário → WAL → Replica → Aplicações de leitura

A réplica recebe continuamente os WALs e reaplica as mudanças.

Isso permite:

• Alta disponibilidade  
• Distribuição de leitura  
• Recuperação rápida em caso de falha  

---

# Estrutura do Projeto

Crie uma pasta para o laboratório.

postgres-replicacao/
│
└── docker-compose.yml

---

# 1) Criar ambiente com Docker

Arquivo **docker-compose.yml**

```yaml
version: "3.9"

services:
  postgres_primary:
    image: bitnami/postgresql:latest
    container_name: postgres_primary
    ports:
      - "5432:5432"
    environment:
      - POSTGRESQL_POSTGRES_PASSWORD=postgres
      - POSTGRESQL_USERNAME=walter
      - POSTGRESQL_PASSWORD=walter123
      - POSTGRESQL_DATABASE=aula_replica
      - POSTGRESQL_REPLICATION_MODE=master
      - POSTGRESQL_REPLICATION_USER=repl_user
      - POSTGRESQL_REPLICATION_PASSWORD=repl123
    volumes:
      - pg_primary_data:/bitnami/postgresql

  postgres_replica:
    image: bitnami/postgresql:latest
    container_name: postgres_replica
    ports:
      - "5433:5432"
    depends_on:
      - postgres_primary
    environment:
      - POSTGRESQL_POSTGRES_PASSWORD=postgres
      - POSTGRESQL_USERNAME=walter
      - POSTGRESQL_PASSWORD=walter123
      - POSTGRESQL_DATABASE=aula_replica
      - POSTGRESQL_REPLICATION_MODE=slave
      - POSTGRESQL_REPLICATION_USER=repl_user
      - POSTGRESQL_REPLICATION_PASSWORD=repl123
      - POSTGRESQL_MASTER_HOST=postgres_primary
      - POSTGRESQL_MASTER_PORT_NUMBER=5432
    volumes:
      - pg_replica_data:/bitnami/postgresql

volumes:
  pg_primary_data:
  pg_replica_data:
```

---

# 2) Subir os containers

Execute no terminal:

```bash
docker compose up -d
```

Verifique os containers:

```bash
docker ps
```

---

# 3) Conectar no banco primário

```bash
docker exec -it postgres_primary psql -U walter -d aula_replica
```

Criar tabela:

```sql
CREATE TABLE vendas (
    id SERIAL PRIMARY KEY,
    cliente VARCHAR(100),
    produto VARCHAR(100),
    valor NUMERIC(10,2),
    data_venda TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

Inserir dados:

```sql
INSERT INTO vendas (cliente, produto, valor)
VALUES
('Ana', 'Notebook', 3500.00),
('Carlos', 'Mouse', 120.00),
('Fernanda', 'Teclado', 250.00);
```

---

# 4) Validar replicação

Conectar na réplica:

```bash
docker exec -it postgres_replica psql -U walter -d aula_replica
```

Consultar:

```sql
SELECT * FROM vendas;
```

---

# 5) Testar atualização contínua

No primário:

```sql
INSERT INTO vendas (cliente, produto, valor)
VALUES
('João', 'Monitor', 980.00),
('Marina', 'Headset', 430.00);
```

Na réplica:

```sql
SELECT * FROM vendas ORDER BY id;
```

---

# 6) Mostrar que a réplica é somente leitura

Na réplica:

```sql
INSERT INTO vendas (cliente, produto, valor)
VALUES ('Teste', 'Produto X', 10.00);
```

Isso deve gerar erro porque a réplica é **read-only**.

---

# 7) Monitoramento

No primário:

```sql
SELECT * FROM pg_stat_replication;
```

Na réplica:

```sql
SELECT pg_is_in_recovery();
```

Verificar WAL:

```sql
SELECT
pg_last_wal_receive_lsn(),
pg_last_wal_replay_lsn(),
pg_last_xact_replay_timestamp();
```

---

# Diferença entre Backup e Replicação

Backup

• Cópia do banco para recuperação futura  
• Proteção contra falhas ou perda de dados  

Replicação

• Mantém outro banco sincronizado  
• Usado para alta disponibilidade  

---

# Resumo

Backup protege o passado.

Replicação sustenta o presente.

Os dois são fundamentais para arquiteturas de dados confiáveis.
