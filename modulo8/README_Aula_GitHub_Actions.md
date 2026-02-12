# README — Aula: GitHub Actions

## Objetivo

Mostrar na prática:

• Automação de processos  
• Execução automática de tarefas  
• Base para CI/CD  

Ferramentas:

→ GitHub  
→ GitHub Actions  

---

## 1) Criar Pasta de Workflow

Criar estrutura:

.github/workflows/

---

## 2) Criar Arquivo

Arquivo:

pipeline.yml

---

## 3) Workflow Simples

```yaml
name: Pipeline Simples

on:
  push:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout do código
        uses: actions/checkout@v3

      - name: Rodar script Python
        run: |
          echo "Pipeline executado com sucesso"
```

---

## 4) Commit

```bash
git add .
git commit -m "Adicionando pipeline"
git push
```

---

## 5) Ver Execução

No GitHub:

→ Aba Actions

---

## Observação

GitHub Actions permite:

• Automação  
• Testes automáticos  
• Deploy  

---

## Estado Final

Pipeline automatizado executando a cada push.
