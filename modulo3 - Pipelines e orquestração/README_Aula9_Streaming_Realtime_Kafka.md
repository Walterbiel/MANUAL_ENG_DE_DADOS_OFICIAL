# README — Aula 9: Streaming e Realtime (com Kafka)

## Objetivo

Mostrar na prática:

• Diferença entre batch e streaming  
• Eventos chegando continuamente  
• Producer publicando mensagens no Kafka  
• Consumer consumindo mensagens em tempo real  

Ferramentas:

→ Kafka (Docker)  
→ Python (producer/consumer)  
→ Biblioteca `confluent-kafka`  

---

## 1) Subir Kafka com Docker

Crie um arquivo chamado `docker-compose.yml`:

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

Subir os containers:

```bash
docker compose up -d
```

Verificar se está rodando:

```bash
docker compose ps
```

---

## 2) Instalar dependência Python

```bash
pip install confluent-kafka
```

---

## 3) Producer (gera eventos)

Crie o arquivo `producer.py`:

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

def delivery_report(err, msg):
    if err is not None:
        print(f"Falha ao entregar: {err}")
    else:
        print(f"Enviado para {msg.topic()} [{msg.partition()}] @ offset {msg.offset()}")

if __name__ == "__main__":
    while True:
        evento = gerar_evento()

        # Publica o evento no Kafka (como bytes)
        producer.produce(
            TOPIC,
            json.dumps(evento).encode("utf-8"),
            callback=delivery_report
        )

        # Processa callbacks de entrega
        producer.poll(0)

        # Simula eventos chegando continuamente
        time.sleep(2)
```

---

## 4) Consumer (lê eventos em tempo real)

Crie o arquivo `consumer.py`:

```python
import json
from confluent_kafka import Consumer

TOPIC = "vendas"

consumer = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "grupo-aula",
    "auto.offset.reset": "earliest"
})

# Inscreve o consumer no tópico
consumer.subscribe([TOPIC])

if __name__ == "__main__":
    print("Consumindo eventos... (CTRL+C para parar)")
    try:
        while True:
            msg = consumer.poll(1.0)

            if msg is None:
                continue

            if msg.error():
                print(f"Erro: {msg.error()}")
                continue

            evento = json.loads(msg.value().decode("utf-8"))
            print("Evento recebido:", evento)

    except KeyboardInterrupt:
        pass
    finally:
        consumer.close()
```

---

## 5) Rodar a Demo

Abra 2 terminais.

Terminal 1 (consumer):

```bash
python consumer.py
```

Terminal 2 (producer):

```bash
python producer.py
```

---

## Exemplo de saída esperada

Consumer:

```text
Consumindo eventos...
Evento recebido: {'ts': '2026-02-12T20:00:00.000Z', 'cliente': 'Ana', 'produto': 'Notebook', 'valor': 4500}
Evento recebido: {'ts': '2026-02-12T20:00:02.000Z', 'cliente': 'Carlos', 'produto': 'Mouse', 'valor': 120}
```

---

## Observação

Streaming = eventos chegando continuamente

Exemplos reais:

• Pagamentos  
• Sensores IoT  
• Logs de aplicação  
• Cliques em site  

Kafka é um dos padrões mais comuns para isso:

Producer → publica eventos  
Topic → canal de eventos  
Consumer → processa eventos em tempo real  

---

## Encerrar e limpar

Parar containers:

```bash
docker compose down
```
