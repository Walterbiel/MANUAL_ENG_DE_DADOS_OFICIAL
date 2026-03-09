# README — Aula: Monitoramento de Pipelines

## Objetivo

Mostrar na prática:

• Como monitorar execuções de pipelines  
• Detectar falhas  
• Medir tempo de execução  
• Criar logs simples  

Ferramentas:

→ Python  
→ Logging  

---

## 1) Criar Pipeline Simples

```python
import time

def extrair():
    time.sleep(1)
    return [100, 200, 300]

def transformar(dados):
    time.sleep(1)
    return [d * 1.1 for d in dados]

def carregar(dados):
    time.sleep(1)
    print("Dados carregados:", dados)
```

---

## 2) Adicionar Monitoramento

```python
import logging
import time

logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def monitorar_pipeline():
    inicio = time.time()
    logging.info("Pipeline iniciado")

    try:
        dados = extrair()
        logging.info("Extração concluída")

        dados = transformar(dados)
        logging.info("Transformação concluída")

        carregar(dados)
        logging.info("Carga concluída")

    except Exception as e:
        logging.error(f"Erro no pipeline: {e}")

    fim = time.time()
    duracao = fim - inicio

    logging.info(f"Pipeline finalizado em {duracao:.2f} segundos")
```

---

## 3) Executar

```python
monitorar_pipeline()
```

---

## 4) Ver Log

Arquivo gerado:

pipeline.log

Exemplo:

```text
Pipeline iniciado
Extração concluída
Transformação concluída
Carga concluída
Pipeline finalizado em 3.01 segundos
```

---

## Observação

Monitoramento permite:

• Detectar falhas  
• Medir performance  
• Criar rastreabilidade  

No mundo real:

Airflow Monitoring  
Datadog  
Prometheus  

---

## Estado Final

Pipeline monitorado com log de execução.
