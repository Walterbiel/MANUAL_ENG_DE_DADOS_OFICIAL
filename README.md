# 📘 Manual da Engenharia de Dados — Formação Essencial (até 5h)

---

## 🧠 MÓDULO 1 — O Mundo Real da Engenharia de Dados (1h)

• Como empresas realmente usam dados para operar e decidir  
• Onde engenharia de dados entra na cadeia de valor  
• Diferença entre analista, cientista e engenheiro de dados  
• Projetos reais e os problemas que ninguém conta  
• Mentalidade de produção: confiabilidade > glamour  

### 🔍 Exemplo prático guiável

Simular uma empresa de e-commerce:

- Sistema de vendas gera dados → banco transacional  
- Marketing usa relatórios → banco analítico  
- Mostrar o caminho do dado da aplicação até o dashboard  

**Objetivo:** visualizar o fluxo ponta a ponta.

---

## 🗄️ MÓDULO 2 — Armazenamento e Comportamento dos Dados (50 min)

• Bancos relacionais e operações CRUD  
• ACID aplicado no mundo real  
• NoSQL e cenários ideais  
• Data Lake e formatos de arquivo  
• Sistemas transacionais vs analíticos  

### 🔍 Exemplos práticos

**DW no SQL Server**
- Criar tabela fato de vendas  
- Criar dimensões cliente e produto  

**MongoDB**
- Armazenar pedidos em JSON  
- Comparar com estrutura relacional  

**Data Lake**
- Criar mini Data Lake no Azure  
- Salvar CSV, JSON e Parquet  
- Comparar tamanho e performance de leitura

**Simular sistema de vendas com Python ou Access**

---

## 🚰 MÓDULO 3 — Ingestão, Pipelines e Orquestração (50 min)

• ETL vs ELT  
• Batch vs Streaming  
• Principais fontes de dados  
• Orquestração de fluxos  
• Falhas, reprocessamento e idempotência  

### 🔍 Exemplos práticos

**Ingestão com SQLAlchemy + Pandas**
- Ler banco transacional  
- Salvar em camada bronze  

**Consumir API pública**
- Transformar JSON em tabela  

**Orquestração com Airflow**
- DAG com ingestão → transformação → carga  

**Visão conceitual**
- Azure Data Factory  
- Apache Hop  

---

## 🏗️ MÓDULO 4 — Arquitetura de Dados Moderna (1h10)

• Data Warehouse, Data Lake e Lakehouse  
• Modelagem dimensional  
• Replicação e backup  
• Segurança e controle de acesso  
• Delta Lake  
• SCD Tipo 1 e Tipo 2  

### 🔍 Exemplos práticos

- Criar DW no SQL Server com modelo estrela  
- Criar mesmo modelo no BigQuery  
- Configurar permissões no Azure  
- Replicação de Postgres com Docker (primário + réplica)  
- Replicação para Azure SQL  
- Implementar SCD Tipo 1 e Tipo 2 no Postgres  

---

## 📊 MÓDULO 5 — Qualidade, Governança e Observabilidade (50 min)

• Validação de dados  
• Duplicidades e controle de schema  
• Linhagem  
• Monitoramento de pipelines  
• Metadados  

### 🔍 Exemplos práticos

- Criar checagens de qualidade com Python  
  - Nulls  
  - Valores fora do padrão  

- Detectar duplicados via SQL  

- Monitorar cargas no Power BI  
  - Tempo de execução  
  - Falhas  

- Demonstrar linhagem conceitual com Octopai  
- Observabilidade com Datadog  

---

## ⚙️ MÓDULO 6 — Performance, Custo e Trade-offs (40 min)

• Particionamento  
• Índices  
• Compressão  
• Custo de processamento  
• Decisões de arquitetura são trocas  

### 🔍 Exemplos práticos

- Criar tabela particionada por data no SQL  
- Particionar dados no Data Lake por ano/mês  
- Comparar CSV vs Parquet em leitura  
- Query com índice vs sem índice  
- Demonstrar otimização de arquivos no Delta Lake  

---

## 🔌 MÓDULO 7 — APIs e Integração entre Sistemas (30 min)

• APIs como ponte entre sistemas  
• Estrutura JSON  
• Autenticação  
• APIs como fonte de dados  

### 🔍 Exemplos práticos

- Quebrar um JSON complexo em colunas  
- Criar API simples com FastAPI  
  - Endpoint que retorna vendas  

- Consumir essa API como se fosse fonte externa  

---

## 🚀 MÓDULO 8 — CI/CD e Ambientes (30 min)

O que separa projeto de estudo de **engenharia de verdade**.

• Ambientes: dev, homolog e produção  
• Versionamento com Git  
• Deploy automatizado  
• Testes em pipelines  
• Infraestrutura como código  

### 🔍 Exemplos práticos guiáveis

**Versionamento**
- Criar repositório Git do pipeline  
- Branch `main` e `dev`  
- Versionar scripts SQL e Python  

**Pipeline de CI**
- Ao fazer push → rodar teste de qualidade de dados  
- Script validando schema  

**Ambiente padronizado**
- Dockerizar banco Postgres  
- Mesmo ambiente para todos  

**Promoção de ambiente**
- Dados de dev → homolog → prod  

**Deploy**
- Conceito de deploy no Airflow ou ADF via Git  

**Objetivo:** mostrar que engenharia de dados também é engenharia de software.

---

# 🎁 BÔNUS PRINCIPAL — Mapa Mental Completo da Engenharia de Dados (Miro)

O aluno recebe um mapa visual gigante, organizado por camadas:

## Camadas do Mapa

### Fontes de Dados  
APIs, Bancos, Arquivos, Streaming  

### Ingestão  
Airflow, ADF, Fivetran, Spark, Kafka  

### Armazenamento  
PostgreSQL, BigQuery, Synapse, S3, ADLS  

### Processamento  
Spark, Databricks, SQL Engines  

### Modelagem  
dbt, SQL, Dimensional Modeling  

### Arquitetura  
DW, Lake, Lakehouse  

### Qualidade  
Great Expectations, testes, validações  

### Observabilidade  
Monitoramento, logs, linhagem  

### Governança  
Catálogo, metadados, acessos  

### Consumo  
Power BI, Tableau, ML, APIs  


---