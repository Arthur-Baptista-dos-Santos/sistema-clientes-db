# `Sistema de Clientes: MySQL + MongoDB`

> Sistema de cadastro de clientes com persistencia dual: MySQL para dados relacionais e MongoDB para log de auditoria completo. Arquitetura em camadas (models, repositories, services), CLI, testes pytest. Sprint 2 2025-2, FIAP.

---

## `Tecnologias`

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![MySQL](https://img.shields.io/badge/MySQL-dados%20relacionais-4479A1)
![MongoDB](https://img.shields.io/badge/MongoDB-auditoria-47A248)
![pytest](https://img.shields.io/badge/pytest-testes-red)
![License](https://img.shields.io/badge/license-MIT-green)

---

## `O que faz`

Sistema CLI de gestao de clientes com:

- **MySQL**: dados cadastrais (nome, CPF, email, status ativo/inativo)
- **MongoDB**: log de auditoria de todas as operacoes (CREATE, UPDATE, DELETE) com dados anteriores/novos
- **Soft delete**: clientes nunca sao removidos fisicamente, apenas marcados como inativos
- **Validacao de CPF**: busca por CPF com verificacao de duplicidade antes do cadastro
- **Testes**: unit tests (models) e integration tests (service) com pytest e fixtures

---

## `Arquitetura`

```
CLI
    |
    ClienteService (src/services/cliente_service.py)
        |
        +-- ClienteRepository (src/repositories/mysql/)
        |       MySQL: CREATE, READ, UPDATE, soft DELETE
        |
        +-- LogRepository (src/repositories/mongodb/)
                MongoDB: cria log de cada operacao com dados_anteriores + dados_novos
```

Decisao de design: MySQL para consistencia ACID e MongoDB para schema-free de logs. Trocar qualquer banco requer apenas editar a camada de repositorio, sem tocar no service.

---

## `Estrutura`

```
sistema-clientes-db/
├── src/
│   ├── models/
│   │   └── cliente.py              dataclass Cliente com to_dict()
│   ├── repositories/
│   │   ├── mysql/
│   │   │   └── cliente_repository.py   CRUD MySQL
│   │   └── mongodb/
│   │       └── log_repository.py       auditoria MongoDB
│   ├── services/
│   │   └── cliente_service.py      logica de negocio + validacoes
│   ├── database/
│   │   ├── mysql_connection.py     context manager MySQL
│   │   └── mongodb_connection.py   context manager MongoDB
│   └── utils/
│       └── exceptions.py           CPFJaExisteException, ClienteNaoEncontradoException
├── config/
│   └── settings.py                 variaveis de ambiente via pydantic
├── scripts/
│   └── init_mysql.sql              DDL do schema MySQL
├── tests/
│   ├── unit/
│   │   └── test_models.py
│   └── integration/
│       └── test_cliente_service.py
├── .env.example
├── pyproject.toml
└── requirements.txt
```

---

## `Instalacao`

```bash
git clone https://github.com/Arthur-Baptista-dos-Santos/sistema-clientes-db.git
cd sistema-clientes-db

python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# Configure .env com suas credenciais MySQL e MongoDB

# Inicializa o schema MySQL
mysql -u root -p < scripts/init_mysql.sql
```

---

## `Testes`

```bash
pip install -r requirements-dev.txt
pytest tests/unit/           # testa apenas os models (sem banco)
pytest tests/integration/    # testa o service com banco real
```

---

## `Conceitos aplicados`

- **`Repository pattern`**: acesso a dados isolado por banco, service nao conhece SQL ou queries Mongo
- **`Service layer`**: toda logica de negocio em `ClienteService`, CLI apenas orquestra
- **`Dual database`**: MySQL para consistencia relacional + MongoDB para auditoria schema-free
- **`Soft delete`**: campo `ativo=False` preserva historico e integridade referencial
- **`Exceptions personalizadas`**: `CPFJaExisteException`, `ClienteNaoEncontradoException` com mensagens claras
- **`pyproject.toml`**: configuracao moderna de projeto Python (substitui setup.py)

---

## `Licenca`

Distribuido sob a licenca MIT. Veja [LICENSE](LICENSE) para mais informacoes.

---

## `Autor`

**Arthur Baptista dos Santos**
RM 565346 · Inteligencia Artificial · FIAP 2025-2026

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Arthur%20Baptista-0077B5?logo=linkedin)](https://linkedin.com/in/arthur-baptista-dos-santos)
[![GitHub](https://img.shields.io/badge/GitHub-Arthur--Baptista--dos--Santos-181717?logo=github)](https://github.com/Arthur-Baptista-dos-Santos)
