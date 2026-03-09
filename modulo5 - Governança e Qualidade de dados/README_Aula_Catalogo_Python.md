
# README — Catálogo de Dados com Python

## Objetivo

Demonstrar como construir um pequeno catálogo de dados utilizando Python, documentando a estrutura dos dados e aplicando regras de qualidade automaticamente.

Este exemplo mostra como combinar:

- **Pydantic** para definir estrutura e contrato de dados
- **Great Expectations** para aplicar regras de qualidade
- **Pandas** para manipulação de dados

O resultado é um mini catálogo orientado por código que descreve os dados e valida sua consistência.

---

# Instalação das dependências

```bash
pip install pydantic great_expectations pandas
```

---

# Visão geral da solução

O catálogo é dividido em duas partes principais:

## 1. Catálogo estrutural

Define:

- colunas da tabela
- tipos de dados
- significado dos campos

Isso funciona como um **contrato de dados**.

## 2. Catálogo de qualidade

Define regras como:

- valores obrigatórios
- unicidade de identificadores
- consistência dos dados

---

# PARTE 1 — Catálogo estrutural com Pydantic

## Criar modelo de dados

```python
from pydantic import BaseModel, Field, EmailStr

class Cliente(BaseModel):
    cliente_id: int = Field(description="Identificador único do cliente")
    nome: str = Field(description="Nome completo do cliente")
    email: EmailStr = Field(description="E-mail do cliente")
```

## Explicação

- **BaseModel** define um modelo estruturado de dados.
- **cliente_id: int** define que o campo deve ser inteiro.
- **nome: str** define que o campo deve ser texto.
- **email: EmailStr** valida automaticamente se o valor parece um e-mail.
- **Field(description=...)** adiciona documentação ao campo.

---

## Teste de criação de registro

```python
cliente = Cliente(
    cliente_id=1,
    nome="Ana Souza",
    email="ana@email.com"
)

print(cliente)
```

Se os tipos estiverem incorretos ou o e-mail inválido, o Pydantic gera erro de validação.

---

# PARTE 2 — Catálogo de qualidade com Great Expectations

## Criar dataset de exemplo

```python
import pandas as pd

df = pd.DataFrame({
    "cliente_id": [1, 2, 3],
    "nome": ["Ana Souza", "Bruno Lima", "Carla Dias"],
    "email": ["ana@email.com", "bruno@email.com", "carla@email.com"]
})

print(df)
```

---

## Criar contexto do Great Expectations

```python
import great_expectations as gx

context = gx.get_context()
```

O contexto gerencia regras, validações e resultados.

---

## Criar validator para o DataFrame

```python
validator = context.sources.pandas_default.read_dataframe(df)
```

O validator é o objeto responsável por aplicar as regras de qualidade.

---

## Criar regras de qualidade

```python
validator.expect_column_values_to_not_be_null("email")
validator.expect_column_values_to_not_be_null("nome")
validator.expect_column_values_to_be_unique("cliente_id")
```

Regras aplicadas:

- e-mail não pode ser nulo
- nome não pode ser nulo
- cliente_id deve ser único

---

## Executar validação

```python
resultado = validator.validate()

print(resultado)
```

O retorno indica:

- se a validação foi bem-sucedida
- quantas regras passaram ou falharam
- detalhes das verificações realizadas

---

# PARTE 3 — Demonstração completa

## Script completo

```python
from pydantic import BaseModel, Field, EmailStr, ValidationError
import pandas as pd
import great_expectations as gx

# =========================
# CONTRATO ESTRUTURAL
# =========================

class Cliente(BaseModel):
    cliente_id: int = Field(description="Identificador único do cliente")
    nome: str = Field(description="Nome completo do cliente")
    email: EmailStr = Field(description="E-mail do cliente")


print("TESTE Pydantic - registro válido")

try:
    cliente_valido = Cliente(
        cliente_id=1,
        nome="Ana Souza",
        email="ana@email.com"
    )
    print(cliente_valido)

except ValidationError as e:
    print(e)


print("TESTE Pydantic - registro inválido")

try:
    cliente_invalido = Cliente(
        cliente_id="abc",
        nome="Bruno Lima",
        email="email_errado"
    )
    print(cliente_invalido)

except ValidationError as e:
    print(e)


# =========================
# DATASETS
# =========================

df_valido = pd.DataFrame({
    "cliente_id": [1, 2, 3],
    "nome": ["Ana Souza", "Bruno Lima", "Carla Dias"],
    "email": ["ana@email.com", "bruno@email.com", "carla@email.com"]
})

df_invalido = pd.DataFrame({
    "cliente_id": [1, 2, 2],
    "nome": ["Ana Souza", None, "Carla Dias"],
    "email": ["ana@email.com", None, "carla@email.com"]
})


# =========================
# FUNÇÃO DE VALIDAÇÃO
# =========================

def validar_dataframe(df, nome_tabela):

    print(f"VALIDANDO: {nome_tabela}")
    print(df)

    context = gx.get_context()
    validator = context.sources.pandas_default.read_dataframe(df)

    validator.expect_column_values_to_not_be_null("email")
    validator.expect_column_values_to_not_be_null("nome")
    validator.expect_column_values_to_be_unique("cliente_id")

    resultado = validator.validate()

    print("Resultado geral:", resultado["success"])

    for regra in resultado["results"]:

        tipo_regra = regra["expectation_config"]["expectation_type"]
        sucesso = regra["success"]

        print(tipo_regra, "->", sucesso)


# =========================
# EXECUÇÃO
# =========================

validar_dataframe(df_valido, "Tabela válida")
validar_dataframe(df_invalido, "Tabela inválida")
```

---

# Resultado

Esse catálogo simples permite:

- documentar a estrutura dos dados
- validar tipos de informação
- aplicar regras de qualidade
- detectar inconsistências automaticamente

---

# Equivalente em ferramentas corporativas

Soluções empresariais que implementam conceitos semelhantes incluem:

- DataHub
- OpenMetadata
- Collibra

Essas plataformas ampliam o conceito adicionando:

- lineage de dados
- owners de datasets
- classificação de dados
- governança centralizada

---

# Conclusão

Um catálogo de dados não precisa necessariamente começar com uma plataforma complexa.

É possível iniciar utilizando código para:

- documentar datasets
- definir contratos de dados
- aplicar regras automáticas de qualidade
- validar pipelines de dados
