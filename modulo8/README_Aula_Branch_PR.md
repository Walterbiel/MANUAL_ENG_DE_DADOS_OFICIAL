# README — Aula: Branch e Pull Request

## Objetivo

Mostrar na prática:

• Como trabalhar em paralelo  
• Como propor mudanças  
• Como integrar código com segurança  

Ferramentas:

→ Git  
→ GitHub  

---

## 1) Criar Nova Branch

```bash
git checkout -b nova-feature
```

---

## 2) Fazer Alterações

Editar arquivos normalmente.

---

## 3) Commit na Branch

```bash
git add .
git commit -m "Nova funcionalidade"
```

---

## 4) Enviar Branch

```bash
git push origin nova-feature
```

---

## 5) Criar Pull Request

No GitHub:

→ Compare & Pull Request

---

## 6) Aprovar e Fazer Merge

Após revisão:

Merge Pull Request

---

## 7) Atualizar Local

```bash
git checkout main
git pull
```

---

## Observação

Branch permite:

• Trabalho isolado  
• Testes seguros  

Pull Request permite:

• Revisão  
• Controle  
• Integração segura  

---

## Estado Final

Código integrado com revisão.
