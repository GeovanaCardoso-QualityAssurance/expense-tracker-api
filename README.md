# 💰 Expense Tracker API

API REST moderna para registo, controle e resumo de despesas financeiras pessoais, desenvolvida com Python, FastAPI e persistência de dados com SQLite/SQLAlchemy.

---

## 🚀 Tecnologias Utilizadas

- **[Python](https://www.python.org/)** (v3.10+)
- **[FastAPI](https://fastapi.tiangolo.com/)** - Framework moderno e de alta performance
- **[Pydantic](https://docs.pydantic.dev/)** - Validação e tipagem rigorosa de dados
- **[SQLAlchemy](https://www.sqlalchemy.org/)** - ORM para manipulação do banco de dados
- **[SQLite](https://www.sqlite.org/)** - Base de dados relacional leve e integrada
- **[Uvicorn](https://www.uvicorn.org/)** - Servidor ASGI assíncrono

---

## 📌 Funcionalidades

- [x] **Criar Despesa:** Registo com descrição, valor, categoria e data automática.
- [x] **Listar Despesas:** Consulta de todos os registos persistidos no banco.
- [x] **Filtrar por Categoria:** Busca facilitada por tipo de gasto (ex: Alimentação, Lazer).
- [x] **Eliminar Despesa:** Remoção por identificador (`id`) com tratamento de erro `404`.
- [x] **Resumo Financeiro:** Cálculo dinâmico do total monetário gasto e contagem de itens.
- [x] **Validação Automática:** Bloqueio de valores negativos e campos inválidos via Pydantic.
- [x] **Documentação Interativa:** Interface Swagger UI gerada automaticamente em `/docs`.

---

## 🛠️ Como Executar Localmente

### 1. Clonar o repositório
```bash
git clone [https://github.com/GeovanaCardoso-QualityAssurance/expense-tracker-api.git](https://github.com/GeovanaCardoso-QualityAssurance/expense-tracker-api.git)
cd expense-tracker-api
