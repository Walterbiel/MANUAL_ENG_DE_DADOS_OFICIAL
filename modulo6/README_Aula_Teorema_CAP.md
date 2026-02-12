# README — Aula: Teorema CAP

## Objetivo

Mostrar na prática:

• O que é o Teorema CAP  
• Trade-offs entre consistência, disponibilidade e tolerância a partições  
• Como sistemas distribuídos fazem escolhas

---

## CAP = 3 propriedades

C → Consistência  
A → Disponibilidade  
P → Tolerância a Partição

Em sistemas distribuídos, você só consegue garantir **2 das 3** ao mesmo tempo.

---

## Simulação em Python

Vamos simular dois nós de banco:

```python
node_A = {"cliente_id": 1, "saldo": 1000}
node_B = {"cliente_id": 1, "saldo": 1000}
```

---

## Atualização em um nó

```python
# Atualização apenas no node_A
node_A["saldo"] = 500
```

Agora:

```python
print("Node A:", node_A)
print("Node B:", node_B)
```

Consistência foi quebrada.

---

## Escolha 1: Consistência

Esperar sincronizar:

```python
node_B["saldo"] = node_A["saldo"]
```

Agora ambos são iguais.

Consistência garantida  
Mas houve atraso → Disponibilidade afetada

---

## Escolha 2: Disponibilidade

Permitir respostas mesmo com diferença:

```python
print("Node B responde mesmo desatualizado:", node_B)
```

Sistema continua disponível  
Mas inconsistência existe

---

## Partição de Rede (simulada)

```python
network_partition = True
```

Enquanto a rede está quebrada:

Você precisa escolher:

Consistência OU Disponibilidade

---

## Observação

Exemplos reais:

CP → bancos financeiros  
AP → redes sociais  

---

## Estado Final

Sistema distribuído sempre escolhe um trade-off.
