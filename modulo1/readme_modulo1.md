# readme_modulo1.md — Módulo 1: O Mundo Real da Engenharia de Dados (Demo OLTP)

Este módulo é **simples e direto**: um mini “sistema de vendas” em **Streamlit** salvando dados em um **banco transacional (OLTP)** no **PostgreSQL**.

Você vai conseguir demonstrar, na prática:

Aplicação (Streamlit) → Inserção no Postgres (tabelas normalizadas) → Consulta e KPIs básicos

---

## 1) O que você vai construir

Um app Streamlit onde você:

- Usa (ou cadastra) **vendedores**
- Usa (ou cadastra) **produtos**
- Registra **vendas** com **itens**
- O app **salva tudo no Postgres** (OLTP)
- Mostra uma aba “Relatórios” com consultas simples (últimas vendas, top produtos, top vendedores)

Sem Docker, sem Mongo, sem dbt. Apenas o essencial para ilustrar **sistema + armazenamento OLTP**.

---

## 2) Pré-requisitos

- Python **3.10+**
- PostgreSQL instalado e rodando localmente
- Um client SQL (DBeaver, pgAdmin ou `psql`)

---

## 3) Estrutura de pasta (dentro de `modulo1/`)

Crie dentro de `MANUAL_ENGENHARIA_DE_DADOS/modulo1`:

```
modulo1/
├─ readme_modulo1.md
├─ requirements.txt
├─ .env.example
├─ sql/
│  ├─ 01_create_db.sql
│  ├─ 02_schema.sql
│  └─ 03_seed.sql
└─ app/
   ├─ app.py
   └─ db.py
```

---

## 4) Instalação do ambiente

### 4.1) Criar venv e instalar dependências

**Opção A — pip/venv (mais comum)**

```bash
cd modulo1
python -m venv .venv

# Linux/Mac
source .venv/bin/activate

# Windows PowerShell
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

### 4.2) `requirements.txt`

Crie o arquivo `requirements.txt` com:

```txt
streamlit==1.37.1
SQLAlchemy==2.0.32
psycopg2-binary==2.9.9
pandas==2.2.2
python-dotenv==1.0.1
```

---

## 5) Configuração do Postgres (OLTP)

### 5.1) Variáveis de ambiente

Crie um arquivo `.env` a partir do `.env.example`.

**`.env.example`**

```env
PG_HOST=localhost
PG_PORT=5432
PG_DB=vendas_oltp
PG_USER=postgres
PG_PASSWORD=postgres
```

---

### 5.2) Criar o banco

Crie o arquivo `sql/01_create_db.sql`:

```sql
CREATE DATABASE vendas_oltp;
```

Execute com um client (DBeaver/pgAdmin) ou via `psql`:

```bash
psql -U postgres -f sql/01_create_db.sql
```

---

### 5.3) Criar o schema (tabelas OLTP)

Crie o arquivo `sql/02_schema.sql`:

```sql
-- Vendedores
CREATE TABLE IF NOT EXISTS sellers (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  active BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Produtos (com estoque)
CREATE TABLE IF NOT EXISTS products (
  id SERIAL PRIMARY KEY,
  sku TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  category TEXT NOT NULL,
  price NUMERIC(12,2) NOT NULL CHECK (price >= 0),
  stock INT NOT NULL DEFAULT 0 CHECK (stock >= 0),
  active BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Venda (cabeçalho)
CREATE TABLE IF NOT EXISTS sales (
  id SERIAL PRIMARY KEY,
  sale_date TIMESTAMP NOT NULL DEFAULT NOW(),
  seller_id INT NOT NULL REFERENCES sellers(id),
  payment_method TEXT NOT NULL,
  notes TEXT,
  total NUMERIC(12,2) NOT NULL DEFAULT 0
);

-- Itens da venda (detalhe)
CREATE TABLE IF NOT EXISTS sale_items (
  id SERIAL PRIMARY KEY,
  sale_id INT NOT NULL REFERENCES sales(id) ON DELETE CASCADE,
  product_id INT NOT NULL REFERENCES products(id),
  quantity INT NOT NULL CHECK (quantity > 0),
  unit_price NUMERIC(12,2) NOT NULL CHECK (unit_price >= 0),
  line_total NUMERIC(12,2) NOT NULL CHECK (line_total >= 0)
);

CREATE INDEX IF NOT EXISTS idx_sales_sale_date ON sales(sale_date);
CREATE INDEX IF NOT EXISTS idx_sales_seller_id ON sales(seller_id);
CREATE INDEX IF NOT EXISTS idx_sale_items_sale_id ON sale_items(sale_id);
```

Execute:

```bash
psql -U postgres -d vendas_oltp -f sql/02_schema.sql
```

---

### 5.4) Seed (dados fake iniciais)

Crie `sql/03_seed.sql`:

```sql
INSERT INTO sellers(name, active)
SELECT v.name, v.active
FROM (VALUES
  ('Ana', TRUE),
  ('Bruno', TRUE),
  ('Carla', TRUE)
) AS v(name, active)
WHERE NOT EXISTS (
  SELECT 1 FROM sellers s WHERE s.name = v.name
);

INSERT INTO products(sku, name, category, price, stock, active)
SELECT v.sku, v.name, v.category, v.price, v.stock, v.active
FROM (VALUES
  ('CAM-001','Camiseta Básica','Camisetas', 59.90, 50, TRUE),
  ('CAL-010','Calça Jeans Slim','Calças', 179.90, 20, TRUE),
  ('VES-002','Vestido Midi','Vestidos', 229.90, 12, TRUE),
  ('JAQ-007','Jaqueta Jeans','Jaquetas', 249.90, 8, TRUE),
  ('BER-003','Bermuda Sarja','Bermudas', 119.90, 15, TRUE)
) AS v(sku, name, category, price, stock, active)
WHERE NOT EXISTS (
  SELECT 1 FROM products p WHERE p.sku = v.sku
);
```

Execute:

```bash
psql -U postgres -d vendas_oltp -f sql/03_seed.sql
```

---

## 6) Código do app (Streamlit + Postgres)

### 6.1) `app/db.py` (conexão Postgres)

Crie `app/db.py`:

```python
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

def _pg_url() -> str:
    host = os.getenv("PG_HOST", "localhost")
    port = os.getenv("PG_PORT", "5432")
    db = os.getenv("PG_DB", "vendas_oltp")
    user = os.getenv("PG_USER", "postgres")
    pwd = os.getenv("PG_PASSWORD", "postgres")
    return f"postgresql+psycopg2://{user}:{pwd}@{host}:{port}/{db}"

_engine = None

def get_engine():
    global _engine
    if _engine is None:
        _engine = create_engine(_pg_url(), pool_pre_ping=True)
    return _engine
```

---

### 6.2) `app/app.py` (interface + gravação OLTP)

Crie `app/app.py`:

```python
import streamlit as st
import pandas as pd
from sqlalchemy import text
from db import get_engine

st.set_page_config(page_title="Vendas OLTP (Loja de Roupas)", layout="wide")
st.title("🧾 Vendas OLTP — Loja de Roupas (Demo simples)")

engine = get_engine()

def q(sql: str, params=None):
    with engine.connect() as conn:
        return conn.execute(text(sql), params or {}).mappings().all()

def create_sale(seller_id: int, payment_method: str, notes: str | None, items: list[dict]) -> int:
    """
    items: [{product_id, quantity, unit_price}]
    - valida estoque
    - cria venda e itens
    - baixa estoque
    - atualiza total
    """
    with engine.begin() as conn:
        # valida estoque com lock (FOR UPDATE) pra ficar "OLTP-like"
        for it in items:
            stock = conn.execute(
                text("SELECT stock FROM products WHERE id = :id FOR UPDATE"),
                {"id": it["product_id"]},
            ).scalar_one()
            if it["quantity"] > stock:
                raise ValueError("Quantidade maior que o estoque para um dos produtos.")

        sale_id = conn.execute(
            text(
                "INSERT INTO sales(seller_id, payment_method, notes, total) "
                "VALUES (:seller_id, :payment_method, :notes, 0) RETURNING id"
            ),
            {"seller_id": seller_id, "payment_method": payment_method, "notes": notes},
        ).scalar_one()

        total = 0.0
        for it in items:
            qty = int(it["quantity"])
            unit_price = float(it["unit_price"])
            line_total = unit_price * qty
            total += line_total

            conn.execute(
                text(
                    "INSERT INTO sale_items(sale_id, product_id, quantity, unit_price, line_total) "
                    "VALUES (:sale_id, :product_id, :quantity, :unit_price, :line_total)"
                ),
                {
                    "sale_id": sale_id,
                    "product_id": it["product_id"],
                    "quantity": qty,
                    "unit_price": unit_price,
                    "line_total": line_total,
                },
            )

            conn.execute(
                text("UPDATE products SET stock = stock - :qty WHERE id = :id"),
                {"qty": qty, "id": it["product_id"]},
            )

        conn.execute(text("UPDATE sales SET total = :total WHERE id = :id"), {"total": total, "id": sale_id})
        return sale_id

tabs = st.tabs(["💳 Registrar venda", "📦 Cadastros", "📈 Relatórios"])

# ---------- Registrar venda ----------
with tabs[0]:
    sellers = q("SELECT id, name FROM sellers WHERE active = TRUE ORDER BY name")
    products = q("SELECT id, sku, name, category, price, stock FROM products WHERE active = TRUE ORDER BY name")

    if not sellers:
        st.error("Sem vendedores ativos. Rode o seed ou cadastre na tabela sellers.")
        st.stop()
    if not products:
        st.error("Sem produtos ativos. Rode o seed ou cadastre na tabela products.")
        st.stop()

    seller_map = {f'{s["name"]} (id={s["id"]})': s["id"] for s in sellers}
    prod_map = {f'{p["name"]} | {p["sku"]} | R$ {float(p["price"]):.2f} | estoque {p["stock"]}': p for p in products}

    col1, col2 = st.columns([1, 1])

    with col1:
        seller_label = st.selectbox("Vendedor", list(seller_map.keys()))
        payment_method = st.selectbox("Pagamento", ["PIX", "Crédito", "Débito", "Dinheiro", "Boleto"])
        notes = st.text_area("Observações (opcional)", placeholder="Ex: desconto, cupom, troca...")

    with col2:
        st.markdown("### Carrinho")
        if "cart" not in st.session_state:
            st.session_state.cart = []

        prod_label = st.selectbox("Produto", list(prod_map.keys()))
        qty = st.number_input("Quantidade", min_value=1, step=1, value=1)

        edit_price = st.toggle("Editar preço unitário?")
        unit_price = float(prod_map[prod_label]["price"])
        if edit_price:
            unit_price = st.number_input("Preço unitário", min_value=0.0, step=1.0, value=float(unit_price))

        if st.button("Adicionar item"):
            p = prod_map[prod_label]
            if int(qty) > int(p["stock"]):
                st.error("Quantidade maior que o estoque.")
            else:
                st.session_state.cart.append({
                    "product_id": p["id"],
                    "sku": p["sku"],
                    "name": p["name"],
                    "category": p["category"],
                    "quantity": int(qty),
                    "unit_price": float(unit_price),
                    "line_total": float(unit_price) * int(qty),
                })
                st.success("Item adicionado ao carrinho.")

        if st.session_state.cart:
            df_cart = pd.DataFrame(st.session_state.cart)
            st.dataframe(df_cart, use_container_width=True, hide_index=True)
            total = float(df_cart["line_total"].sum())
            st.metric("Total", f"R$ {total:.2f}")

            a, b = st.columns(2)
            with a:
                if st.button("Limpar carrinho"):
                    st.session_state.cart = []
                    st.rerun()

            with b:
                if st.button("Finalizar venda", type="primary"):
                    try:
                        items = [
                            {"product_id": r["product_id"], "quantity": r["quantity"], "unit_price": r["unit_price"]}
                            for r in st.session_state.cart
                        ]
                        sale_id = create_sale(
                            seller_id=seller_map[seller_label],
                            payment_method=payment_method,
                            notes=notes.strip() if notes.strip() else None,
                            items=items,
                        )
                        st.success(f"Venda registrada com sucesso! sale_id={sale_id}")
                        st.session_state.cart = []
                        st.rerun()
                    except Exception as e:
                        st.error(f"Erro ao finalizar venda: {e}")
        else:
            st.info("Adicione itens para finalizar a venda.")

# ---------- Cadastros ----------
with tabs[1]:
    st.subheader("Cadastros (visualização)")
    c1, c2 = st.columns(2)

    with c1:
        st.markdown("### Vendedores (sellers)")
        st.dataframe(pd.DataFrame(q("SELECT id, name, active FROM sellers ORDER BY name")),
                     use_container_width=True, hide_index=True)

    with c2:
        st.markdown("### Produtos (products)")
        st.dataframe(pd.DataFrame(q("SELECT id, sku, name, category, price, stock, active FROM products ORDER BY name")),
                     use_container_width=True, hide_index=True)

    st.caption("Nesta versão do módulo, o cadastro pode ser feito via SQL (seed) ou direto no banco. O foco aqui é transação OLTP.")

# ---------- Relatórios ----------
with tabs[2]:
    st.subheader("Relatórios (consultas simples no OLTP)")

    colA, colB = st.columns([1, 1])

    with colA:
        st.markdown("### Últimas vendas")
        sales = q(
            "SELECT s.id, s.sale_date, se.name AS seller, s.payment_method, s.total "
            "FROM sales s JOIN sellers se ON se.id = s.seller_id "
            "ORDER BY s.sale_date DESC LIMIT 30"
        )
        st.dataframe(pd.DataFrame(sales), use_container_width=True, hide_index=True)

    with colB:
        st.markdown("### Top produtos (por valor vendido)")
        top_products = q(
            "SELECT p.name AS product, SUM(si.quantity) AS qtd, SUM(si.line_total) AS total "
            "FROM sale_items si JOIN products p ON p.id = si.product_id "
            "GROUP BY p.name ORDER BY total DESC LIMIT 10"
        )
        st.dataframe(pd.DataFrame(top_products), use_container_width=True, hide_index=True)

    st.markdown("### Top vendedores")
    top_sellers = q(
        "SELECT se.name AS seller, COUNT(*) AS qtd_vendas, SUM(s.total) AS total "
        "FROM sales s JOIN sellers se ON se.id = s.seller_id "
        "GROUP BY se.name ORDER BY total DESC"
    )
    st.dataframe(pd.DataFrame(top_sellers), use_container_width=True, hide_index=True)
```

---

## 7) Rodar o app

Na pasta `modulo1/`:

```bash
streamlit run app/app.py
```

Abra no navegador:

- http://localhost:8501

---

## 8) Script de demo (fala de sala, 3 minutos)

1) “Isso aqui é OLTP: sistema registrando operação do dia a dia.”  
2) “Repare nas tabelas: `sales` (cabeçalho) e `sale_items` (itens).”  
3) “Ao finalizar venda, o app faz uma **transação** e baixa o **estoque**.”  
4) “A aba relatórios lê o próprio OLTP só pra enxergar resultados rápidos.”

---

## 9) Solução de problemas (as 3 causas mais comuns)

- **Credenciais erradas** no `.env` (user/senha/porta/banco)
- Banco não existe (não rodou `CREATE DATABASE`)
- Não rodou schema/seed (`02_schema.sql` e `03_seed.sql`)

---

Pronto. Esse é o “Módulo 1” com o mínimo necessário para ilustrar **aplicação + banco transacional**.
