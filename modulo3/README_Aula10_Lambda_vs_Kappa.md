# README — Aula 10: Arquitetura Lambda vs Kappa

## Objetivo

Mostrar na prática:

• O problema que Lambda e Kappa resolvem (batch + realtime)  
• Como os componentes se conectam  
• Diferença entre ter 2 pipelines (Lambda) vs 1 pipeline (Kappa)  
• Exemplo simples com Kafka (stream) + processamento batch (arquivo)  

Ferramentas (demo):

→ Kafka (Docker)  
→ Python (consumer + batch)  
→ Arquivos CSV (batch)  

---

## Conceitos (bem direto)

### Lambda (2 caminhos)
Lambda usa **2 pipelines** para o mesmo dado:

• Speed Layer → streaming (baixa latência)  
• Batch Layer → processamento completo (consistência)  
• Serving Layer → unifica os resultados para consumo

Trade-off: mais complexo (2 lógicas, 2 caminhos)

---

### Kappa (1 caminho)
Kappa tenta manter **1 pipeline**:

• Tudo é evento (stream)  
• Reprocessamento = “replay” dos eventos (lendo o tópico de novo)  
• Menos duplicidade de lógica

Trade-off: depende muito do log de eventos e da capacidade de reprocessar.

---

## Diagrama mental rápido

### Lambda

```text
           +-------------------+
           |    Data Sources   |
           +---------+---------+
                     |
        +------------+-------------+
        |                          |
+-------v--------+         +-------v--------+
|  Speed Layer   |         |  Batch Layer   |
| (Streaming)    |         | (Full Process) |
+-------+--------+         +-------+--------+
        |                          |
        +------------+-------------+
                     |
             +-------v--------+
             | Serving Layer  |
             | (Query / API)  |
             +----------------+
```

### Kappa

```text
+-------------------+
|    Data Sources   |
+---------+---------+
          |
   +------v------+
   | Event Log   |  (Kafka topic)
   +------+------+          |       \  replay
   +------v------+     | Stream Proc |<--+
   +------+------+          |          +------v------+     | Serving     |   |
   +-------------+---+
```

---

## Demo 1 — Streaming (Kafka) = Speed Layer (Lambda) e também base do Kappa

### 1) Subir Kafka com Docker

`docker-compose.yml`:

```yaml
version: "3.8"
services:
  zookeeper:
    image: confluentinc/cp-zookeeper:7.6.1
    environment:
      ZOOKEEPER_CLIENT_PORT: 2181
    ports:
      - "2181:2181"

  kafka:
    image: confluentinc/cp-kafka:7.6.1
    depends_on:
      - zookeeper
    ports:
      - "9092:9092"
    environment:
      KAFKA_BROKER_ID: 1
      KAFKA_ZOOKEEPER_CONNECT: "zookeeper:2181"
      KAFKA_LISTENERS: "PLAINTEXT://0.0.0.0:9092"
      KAFKA_ADVERTISED_LISTENERS: "PLAINTEXT://localhost:9092"
      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
```

Subir:

```bash
docker compose up -d
```

---

### 2) Instalar dependências

```bash
pip install confluent-kafka pandas
```

---

### 3) Producer (gera eventos)

`producer.py`:

```python
import json
import time
import random
from datetime import datetime
from confluent_kafka import Producer

TOPIC = "vendas"

producer = Producer({"bootstrap.servers": "localhost:9092"})

def gerar_evento():
    clientes = ["Ana", "Carlos", "Fernanda"]
    produtos = ["Notebook", "Mouse", "Teclado"]
    return {
        "ts": datetime.utcnow().isoformat(),
        "cliente": random.choice(clientes),
        "produto": random.choice(produtos),
        "valor": random.randint(50, 5000),
    }

if __name__ == "__main__":
    while True:
        evento = gerar_evento()
        producer.produce(TOPIC, json.dumps(evento).encode("utf-8"))
        producer.flush()
        print("Evento enviado:", evento)
        time.sleep(2)
```

---

### 4) Consumer (processa em tempo real)

`consumer_realtime.py`:

```python
import json
from confluent_kafka import Consumer

TOPIC = "vendas"

consumer = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "grupo-realtime",
    "auto.offset.reset": "latest"  # realtime: começa do fim
})

consumer.subscribe([TOPIC])

if __name__ == "__main__":
    print("Consumindo em tempo real... (CTRL+C para parar)")
    try:
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                print("Erro:", msg.error())
                continue

            evento = json.loads(msg.value().decode("utf-8"))
            print("Realtime:", evento)

    except KeyboardInterrupt:
        pass
    finally:
        consumer.close()
```

---

## Demo 2 — Batch (arquivo) = Batch Layer (Lambda)

### 1) Arquivo batch (simulando fechamento diário)

`vendas_batch.csv`:

```csv
cliente,produto,valor
Ana,Notebook,5000
Carlos,Mouse,100
Ana,Teclado,300
Fernanda,Mouse,120
```

---

### 2) Processamento batch (agregação completa)

`batch_process.py`:

```python
import pandas as pd

df = pd.read_csv("vendas_batch.csv")

df_agg = (
    df.groupby("cliente", as_index=False)["valor"]
      .sum()
      .rename(columns={"valor": "total_valor"})
)

print("Batch (total por cliente):")
print(df_agg)
```

---

## Como isso vira Lambda vs Kappa (o pulo do gato)

### Lambda (na prática)
• Speed layer = `consumer_realtime.py` (resultado rápido)  
• Batch layer = `batch_process.py` (resultado completo)  
• Serving layer = “um lugar” que junta os dois (pode ser um banco/redis/dw)

Na aula você pode só explicar a Serving Layer sem implementar.

---

### Kappa (na prática)
• Um único caminho = Kafka + processamento stream  
• Reprocessamento = consumir desde o começo do tópico (replay)

Exemplo simples de replay:

`consumer_replay.py`:

```python
import json
from confluent_kafka import Consumer

TOPIC = "vendas"

consumer = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "grupo-replay",
    "auto.offset.reset": "earliest"  # replay: começa do início
})

consumer.subscribe([TOPIC])

if __name__ == "__main__":
    print("Replay do tópico (do início)...")
    try:
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                print("Erro:", msg.error())
                continue

            evento = json.loads(msg.value().decode("utf-8"))
            print("Replay:", evento)

    except KeyboardInterrupt:
        pass
    finally:
        consumer.close()
```

---

## Rodar a aula (passo a passo)

Terminal 1 (realtime):

```bash
python consumer_realtime.py
```

Terminal 2 (producer):

```bash
python producer.py
```

Terminal 3 (batch):

```bash
python batch_process.py
```

Terminal 4 (replay - opcional):

```bash
python consumer_replay.py
```

---

## Encerrar e limpar

```bash
docker compose down
```

---

## Observação final

Lambda é ótima quando:

• Você precisa de realtime e também de “verdade final” consolidada  
• Você aceita ter duas lógicas (mais custo e complexidade)

Kappa é ótima quando:

• Kafka/Log é o coração do sistema  
• Reprocessar eventos é parte do jogo  
• Você quer reduzir duplicidade e simplificar a arquitetura
