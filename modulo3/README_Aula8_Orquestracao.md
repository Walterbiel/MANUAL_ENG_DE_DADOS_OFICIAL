# README — Aula 8: Orquestração

## Objetivo

Mostrar na prática:

• O que é orquestração  
• Diferença entre executar scripts manualmente vs fluxo controlado  
• Encadeamento de tarefas  

Ferramenta:

→ Python (simulação simples de orquestração)

---

## Cenário

Pipeline com 3 etapas:

1. Extração  
2. Transformação  
3. Carga  

Sem orquestração → rodar tudo manualmente  
Com orquestração → fluxo automatizado

---

## Script de Extração

```python
def extrair_dados():
    print("Extraindo dados...")
    return [
        {"cliente": "Ana", "valor": 5000},
        {"cliente": "Carlos", "valor": 100},
        {"cliente": "Ana", "valor": 300}
    ]
```

---

## Script de Transformação

```python
def transformar_dados(dados):
    print("Transformando dados...")
    resultado = {}

    for d in dados:
        cliente = d["cliente"]
        valor = d["valor"] * 1.1

        if cliente not in resultado:
            resultado[cliente] = 0

        resultado[cliente] += valor

    return resultado
```

---

## Script de Carga

```python
def carregar_dados(dados):
    print("Carregando dados...")
    for cliente, total in dados.items():
        print(f"Inserindo: {cliente} - {total}")
```

---

## Orquestrador

```python
def pipeline_orquestrado():
    dados = extrair_dados()
    dados_transformados = transformar_dados(dados)
    carregar_dados(dados_transformados)

pipeline_orquestrado()
```

---

## Execução Esperada

```text
Extraindo dados...
Transformando dados...
Carregando dados...
Inserindo: Ana - 5830.0
Inserindo: Carlos - 110.0
```

---

## Observação

Orquestração controla:

• Ordem  
• Dependência  
• Execução  

No mundo real:

Airflow  
Prefect  
Dagster  

---

## Estado Final

Pipeline executado de ponta a ponta de forma controlada.
