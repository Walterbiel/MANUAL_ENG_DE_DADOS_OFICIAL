# README --- Catálogo de Dados com Python

## Objetivo

Demonstrar como construir um pequeno **catálogo de dados utilizando
Python**, documentando a estrutura dos dados e aplicando **regras de
qualidade automaticamente**.

Este exemplo combina três ferramentas:

-   **Pydantic** para definição de estrutura e contrato de dados
-   **Great Expectations** para validação e regras de qualidade
-   **Pandas** para manipulação e simulação de datasets

O resultado é um **mini catálogo orientado por código**, capaz de:

-   documentar datasets
-   definir contratos de dados
-   validar consistência de informações

------------------------------------------------------------------------

## Instalação das dependências

``` bash
pip install pydantic great_expectations pandas
```

------------------------------------------------------------------------

## Visão geral da solução

O catálogo é dividido em duas camadas principais.

### 1. Catálogo estrutural

Define a **estrutura dos dados**:

-   colunas
-   tipos
-   significado dos campos

Isso funciona como um **contrato de dados (Data Contract)**.

### 2. Catálogo de qualidade

Define **expectativas de qualidade**, como:

-   campos obrigatórios
-   unicidade de identificadores
-   consistência de valores

Essas regras permitem validar automaticamente datasets antes de
utilizá-los em pipelines ou análises.

------------------------------------------------------------------------

## PARTE 1 --- Catálogo estrutural com Pydantic

### Criando o modelo de dados

``` python
from pydantic import BaseModel, Field, EmailStr

class Cliente(BaseModel):
    cliente_id: int = Field(description="Identificador único do cliente")
    nome: str = Field(description="Nome completo do cliente")
    email: EmailStr = Field(description="E-mail do cliente")
```

### Explicação

-   **BaseModel** define um modelo estruturado de dados
-   **cliente_id: int** define que o campo deve ser inteiro
-   **nome: str** define que o campo deve ser texto
-   **email: EmailStr** valida automaticamente se o valor possui formato
    de e-mail
-   **Field(description=...)** adiciona documentação ao campo

Esse modelo passa a funcionar como um **contrato estrutural de dados**.

------------------------------------------------------------------------

### Teste de criação de registro

``` python
cliente = Cliente(
    cliente_id=1,
    nome="Ana Souza",
    email="ana@email.com"
)

print(cliente)
```

Se os tipos estiverem incorretos ou o e-mail inválido, o Pydantic gera
um erro de validação.

------------------------------------------------------------------------

## PARTE 2 --- Catálogo de qualidade com Great Expectations

### Criar dataset de exemplo

``` python
import pandas as pd

df = pd.DataFrame({
    "cliente_id": [1, 2, 3],
    "nome": ["Ana Souza", "Bruno Lima", "Carla Dias"],
    "email": ["ana@email.com", "bruno@email.com", "carla@email.com"]
})

print(df)
```

------------------------------------------------------------------------

### Criar contexto do Great Expectations

``` python
import great_expectations as gx

context = gx.get_context()
```

O **contexto** gerencia:

-   regras de qualidade
-   validações
-   resultados das verificações

------------------------------------------------------------------------

### Criar validator para o DataFrame

Na versão atual do Great Expectations, é necessário criar um
**Datasource** e um **Batch** antes da validação.

``` python
datasource = context.data_sources.add_pandas("pandas_source")

data_asset = datasource.add_dataframe_asset(
    name="clientes_asset"
)

batch_definition = data_asset.add_batch_definition_whole_dataframe(
    "clientes_batch"
)

batch = batch_definition.get_batch(
    batch_parameters={"dataframe": df}
)

validator = context.get_validator(batch=batch)
```

O **validator** é o objeto responsável por aplicar as regras de
qualidade.

------------------------------------------------------------------------

### Criar regras de qualidade

``` python
validator.expect_column_values_to_not_be_null("email")
validator.expect_column_values_to_not_be_null("nome")
validator.expect_column_values_to_be_unique("cliente_id")
```

Regras aplicadas:

-   **email** não pode ser nulo
-   **nome** não pode ser nulo
-   **cliente_id** deve ser único

------------------------------------------------------------------------

### Executar validação

``` python
resultado = validator.validate()

print(resultado)
```

O retorno inclui:

-   status geral da validação
-   resultado individual de cada regra
-   métricas de qualidade

------------------------------------------------------------------------

## Resultado

Esse catálogo simples permite:

-   documentar a estrutura dos dados
-   validar tipos de informação
-   aplicar regras de qualidade
-   detectar inconsistências automaticamente

------------------------------------------------------------------------

## Conclusão

Um catálogo de dados não precisa necessariamente começar com uma
plataforma complexa.

É possível iniciar utilizando **código para estruturar e validar
dados**, criando:

-   contratos de dados
-   regras de qualidade
-   documentação automatizada

Esse tipo de abordagem é especialmente útil para:

-   pipelines de dados
-   engenharia de dados
-   validação de datasets antes de ingestão ou análise
