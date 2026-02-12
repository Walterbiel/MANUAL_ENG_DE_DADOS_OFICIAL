# README — Aula 3: ACID e Transações

## Objetivo

Mostrar na prática como transações protegem a integridade dos dados e como os pilares do ACID aparecem no dia a dia.

→ A = Atomicidade (tudo ou nada)  
→ C = Consistência (regras do banco sempre respeitadas)  
→ I = Isolamento (uma transação não “vaza” na outra)  
→ D = Durabilidade (commit gravou, acabou: não volta)

---

## Criar Tabela de Exemplo

**Contexto:** vamos simular uma transferência bancária simples entre duas contas.

```sql
-- Tabela de contas (bem simples para o exemplo)
CREATE TABLE contas (
    id INT PRIMARY KEY,
    nome VARCHAR(100),
    saldo DECIMAL(10,2)
);
```

---

## Inserir Dados Iniciais

**Contexto:** duas contas com saldo para permitir transferências.

```sql
INSERT INTO contas (id, nome, saldo)
VALUES
(1, 'Ana', 1000.00),
(2, 'Carlos', 500.00);
```

---

## SELECT Inicial

**Contexto:** confirmar estado inicial antes de qualquer transação.

```sql
SELECT * FROM contas;
```

---

## Transação de Transferência (COMMIT)

**O que demonstra:**  
• **Atomicidade** (as duas operações devem acontecer juntas)  
• **Durabilidade** (após o COMMIT, o estado fica persistido)

```sql
BEGIN TRANSACTION; -- Inicia a transação

-- Debita 200 da conta 1 (Ana)
UPDATE contas
SET saldo = saldo - 200
WHERE id = 1;

-- Credita 200 na conta 2 (Carlos)
UPDATE contas
SET saldo = saldo + 200
WHERE id = 2;

COMMIT; -- Confirma as mudanças definitivamente
```

---

## Validar Resultado

**Contexto:** confirmar que o COMMIT persistiu as alterações.

```sql
SELECT * FROM contas;
```

---

## Simulação de Falha (ROLLBACK)

**O que demonstra:**  
• **Atomicidade** (se uma parte falha, nada deve ser aplicado)  
• Na prática, isso evita transferências “pela metade”

```sql
BEGIN TRANSACTION; -- Inicia a transação

-- Debita 300 da conta 1 (Ana)
UPDATE contas
SET saldo = saldo - 300
WHERE id = 1;

-- Erro simulado: tentativa de creditar em uma conta que não existe
UPDATE contas
SET saldo = saldo + 300
WHERE id = 99;

ROLLBACK; -- Desfaz tudo que aconteceu dentro da transação
```

---

## Validar que Nada Mudou

**Contexto:** após o ROLLBACK, os saldos devem continuar iguais ao estado anterior.

```sql
SELECT * FROM contas;
```

---

## Exemplo Direto de Atomicidade (ROLLBACK proposital)

**O que demonstra:**  
• “Tudo ou nada” mesmo quando as duas queries são válidas  
• ROLLBACK volta ao estado anterior

```sql
BEGIN TRANSACTION; -- Inicia a transação

-- Transferência válida
UPDATE contas
SET saldo = saldo - 100
WHERE id = 1;

UPDATE contas
SET saldo = saldo + 100
WHERE id = 2;

ROLLBACK; -- Mesmo sendo válido, cancela tudo
```

---

## Exemplo de Consistência (Regra de Negócio no Banco)

**O que demonstra:**  
• O banco pode impor regras para evitar dados inválidos  
• Ex: saldo não pode ser negativo

```sql
-- Regra: saldo nunca pode ficar negativo
ALTER TABLE contas
ADD CONSTRAINT saldo_nao_negativo CHECK (saldo >= 0);
```

---

## Teste da Regra (Consistência)

**O que demonstra:**  
• O banco bloqueia a operação por violar a regra de consistência  
• Em produção, isso protege o dado até quando o app erra

```sql
BEGIN TRANSACTION; -- Inicia transação para não “sujar” o banco

-- Tentativa de violar a regra (saldo negativo)
UPDATE contas
SET saldo = -100
WHERE id = 1;

ROLLBACK; -- Garante que o banco fica limpo para continuar a aula
```

---

## (Opcional) Isolamento na prática (conceito)

**Explicação rápida:** isolamento controla como uma transação “enxerga” dados que outra transação está alterando.  
Na aula, você pode comentar os níveis mais comuns:

• READ COMMITTED (padrão) → evita ler dados não confirmados  
• REPEATABLE READ → evita que um SELECT “mude” dentro da transação  
• SERIALIZABLE → mais forte (parece que transações rodam uma por vez)

```sql
-- Exemplo: definir nível de isolamento (varia por cenário)
SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
```

---

## Estado Final

```sql
SELECT * FROM contas;
```
