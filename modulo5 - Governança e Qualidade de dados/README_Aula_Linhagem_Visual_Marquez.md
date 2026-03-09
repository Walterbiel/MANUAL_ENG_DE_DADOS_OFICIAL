# README — Aula: Linhagem Visual com Marquez

## Objetivo

Mostrar na prática:

• Como visualizar linhagem de dados  
• Como conectar Python com uma UI de linhagem  
• Como rastrear origem → transformação → destino  

Ferramentas:

→ OpenLineage  
→ Marquez (UI visual)  
→ Python  

---

## 1) Subir UI de Linhagem (Marquez)

Crie o arquivo:

docker-compose.yml

```yaml
version: '3.7'

services:
  marquez:
    image: marquezproject/marquez:latest
    ports:
      - "5000:5000"
```

Subir:

```bash
docker compose up -d
```

Abrir no navegador:

```
http://localhost:5000
```

---

## 2) Instalar Cliente Python

```bash
pip install openlineage-python
```

---

## 3) Criar Evento de Linhagem

```python
from openlineage.client import OpenLineageClient
from openlineage.client.run import Run, Job, Dataset, RunEvent

client = OpenLineageClient(url="http://localhost:5000")

run = Run(runId="123")
job = Job(namespace="aula", name="pipeline_vendas")

inputs = [
    Dataset(namespace="aula", name="clientes"),
    Dataset(namespace="aula", name="vendas")
]

outputs = [
    Dataset(namespace="aula", name="vendas_agrupadas")
]

event = RunEvent(
    eventType="COMPLETE",
    run=run,
    job=job,
    inputs=inputs,
    outputs=outputs
)

client.emit(event)
```

---

## 4) Resultado na UI

Após executar o script:

Acesse novamente:

```
http://localhost:5000
```

Você verá:

clientes  
vendas  
↓  
pipeline_vendas  
↓  
vendas_agrupadas  

Representados como um grafo.

---

## O que isso demonstra?

Origem → Processo → Destino

Linhagem visual.

---

## Equivalente Corporativo

Ferramentas que fazem isso em escala:

DataHub  
Collibra  
Atlan  

---

## Encerrar

```bash
docker compose down
```
