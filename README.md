# Digital Banking Platform

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Pytest](https://img.shields.io/badge/Tests-112%20Passed-brightgreen)
![Coverage](https://img.shields.io/badge/Coverage-76%25-yellow)
![Version](https://img.shields.io/badge/Version-0.3.0-blue)
![Status](https://img.shields.io/badge/Status-In--development-orange)

[English](#english) | [Português](#português)

---

## English

### Overview

Digital Banking Platform is a Python-based banking application designed to simulate financial operations and demonstrate backend software engineering practices.

The project is developed incrementally, focusing on business logic, modular architecture, data integrity, automated testing, exception handling, code quality, maintainability, and version control.

### Project Status

- Latest published version: 0.3.0
- Status: In development — Repository Pattern
- Current milestone: Repository contracts and in-memory customer repository
- Automated tests: 112 passed
- Overall statement coverage: 76%
- BankAccount and TransactionHistory model statement coverage: 100% (previous report)

Current metrics describe the development code; published releases retain their historical metrics.

### Release History

| Version | Milestone | Automated tests passed | Statement coverage | Classification |
|---|---|---:|---:|---|
| v0.1.0 | Initial Release | 54 | 51% | Published pre-release |
| v0.2.0 | Object-Oriented Banking | 59 | 57% | Published pre-release |
| v0.3.0 | REST API & Database Connection | 88 | 72% | Published pre-release |

Key changes in v0.2.0: object-oriented customer and account models, read-only balance, encapsulated transaction history, Decimal monetary calculations, and transaction history composition and delegation.

Key changes in v0.3.0: FastAPI REST endpoints for customers, accounts and financial operations, Pydantic schemas, OpenAPI documentation, PostgreSQL connection infrastructure and SQLAlchemy session management. Banking data remains in memory.

### Features

- Object-oriented customer and bank account models
- Read-only account balance through a property
- Customer registration and management
- Multiple bank accounts per customer
- Customer and account lookup
- Duplicate identifier prevention
- Customer existence validation
- Deposit validation and processing
- Withdrawal validation and processing
- Decimal-based monetary calculations with two decimal places and ROUND_HALF_UP rounding
- Rejection of amounts rounded to zero or amounts that cannot be normalized
- Independent account balances
- Independent transaction histories through object composition
- Encapsulated transaction history with defensive deep copies
- Available balance consultation
- Bank statement generation
- Financial transaction registration
- Total deposits and withdrawals calculation
- Command-line interface (CLI)
- Business rule validation
- Financial input validation
- Exception handling
- Rejection of invalid, negative, zero and non-finite financial inputs
- Automatic retry after invalid input
- Reusable account selection logic
- Automated unit testing
- Statement coverage analysis
- FastAPI REST API foundation with welcome and health endpoints
- Customer registration and lookup through REST endpoints
- Separate Pydantic request and response schemas with email validation
- Reuse of customer business rules and HTTP error handling (404, 409, 422)
- Bank account registration and lookup through REST endpoints
- Account request and response schemas, with Decimal balance serialized as a string
- Duplicate account and customer existence validation
- Deposit, withdrawal and balance consultation through REST endpoints
- Decimal transaction request schema and reuse of BankAccount financial rules
- HTTP error handling for rejected operations (400), missing accounts (404) and invalid requests (422)
- Transaction statement retrieval through REST with nested response schemas and Decimal amounts serialized as strings
- Interactive OpenAPI documentation (Swagger UI)
- PostgreSQL connection infrastructure using SQLAlchemy and Psycopg
- Environment-based database configuration and automatic session cleanup
- Shared SQLAlchemy declarative base and initial CustomerORM, BankAccountORM and TransactionORM mappings
- ORM metadata and instance tests without a running database
- Foreign key mappings from accounts to customers and transactions to accounts
- Bidirectional one-to-many ORM relationships using `relationship()` and `back_populates`
- Required customer email mapping (`VARCHAR(254)`)
- Alembic initial migration with PostgreSQL primary and foreign key constraints
- Automated migration configuration and revision tests without a database connection
- Abstract repository contracts for customers, bank accounts and transactions
- Dictionary-backed customer repository with independent storage per instance

Monetary inputs are parsed directly from strings into `Decimal`. Deposits and withdrawals are normalized to two decimal places using `ROUND_HALF_UP` before balance updates; withdrawals are checked against the available balance after normalization.

Each `BankAccount` creates its own `TransactionHistory` instance and delegates transaction registration and retrieval to it. The `BankAccount.history` property continues to return an independent deep copy. The redundant `get_statement()` helper was removed; the CLI now reads the property directly.

### Technologies and Tools

| Technology | Purpose |
|---|---|
| Python 3.13 | Backend development |
| FastAPI 0.168.1 | REST API framework |
| Uvicorn | ASGI server |
| PostgreSQL | Relational database; connection infrastructure and migrated schema |
| SQLAlchemy 2.1.10 | Database engine, session management and ORM mapping |
| Psycopg 3.3.10 | PostgreSQL driver |
| Alembic 1.20.1 | Database schema versioning and migrations |
| python-dotenv | Local environment variable loading |
| Pydantic | Request and response schemas and email validation |
| TestClient | HTTP endpoint testing |
| Decimal (standard library) | Decimal monetary arithmetic |
| Pytest 9.2.0 | Automated testing |
| Pytest-cov 7.1.0 | Code coverage integration |
| Coverage 7.18.0 | Statement coverage measurement |
| Git | Version control |
| GitHub | Repository management and collaboration |
| Visual Studio Code | Development environment |
| Virtualenv (venv) | Dependency isolation |

### Engineering Practices

- Object-oriented programming (OOP)
- Balance and transaction history encapsulation
- Defensive copying of mutable transaction data
- Centralized monetary normalization in the bank account model
- Modular architecture
- Single Responsibility Principle (SRP), object composition and method delegation
- Repository Pattern and Dependency Inversion Principle (DIP) foundations
- Abstract base classes (`ABC`) and `@abstractmethod`
- Type hints
- Function documentation using docstrings
- DRY (Don't Repeat Yourself)
- Defensive programming
- Exception handling
- Code refactoring
- Unit testing
- Test parametrization
- Test fixtures
- Monkeypatch
- Mocking and environment-based configuration
- Database session lifecycle management
- Separation of domain models and ORM mappings
- Type-only imports with `TYPE_CHECKING` and centralized runtime model registration
- Code coverage analysis
- Code review
- Feature branches
- Pull requests
- Conventional Commits

### Project Structure

```text
digital-banking-platform/
├── alembic/
│   ├── versions/
│   │   └── 914fcd58a50d_create_initial_banking_tables.py
│   ├── env.py
│   ├── README
│   └── script.py.mako
├── app/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   └── schemas.py
│   ├── accounts.py
│   ├── banking.py
│   ├── customers.py
│   ├── database/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── connection.py
│   │   └── models/
│   │       ├── __init__.py
│   │       ├── bank_account.py
│   │       ├── customer.py
│   │       └── transaction.py
│   ├── main.py
│   ├── validators.py
│   ├── repositories/
│   │   ├── __init__.py
│   │   ├── customer_repository.py
│   │   ├── bank_account_repository.py
│   │   ├── transaction_repository.py
│   │   └── in_memory_customer_repository.py
│   └── models/
│       ├── __init__.py
│       ├── bank_account.py
│       ├── customer.py
│       └── transaction_history.py
├── tests/
│   ├── test_accounts.py
│   ├── test_api.py
│   ├── test_bank_account_model.py
│   ├── test_banking.py
│   ├── test_customer_model.py
│   ├── test_customers.py
│   ├── test_database_connection.py
│   ├── test_database_migrations.py
│   ├── test_orm_models.py
│   ├── test_repositories.py
│   ├── test_transaction_history.py
│   └── test_validators.py
├── docs/
│   ├── banking-core-tests.md
│   ├── customer-account-management-tests.md
│   └── automated-testing.md
├── .env.example
├── .gitignore
├── alembic.ini
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| customers.py | Customer registration, lookup and validation |
| accounts.py | Bank account creation, lookup and validation |
| banking.py | Decimal-based deposit and withdrawal totals |
| models/bank_account.py | Bank account model, encapsulated balance, monetary normalization, deposits, withdrawals and delegation to TransactionHistory |
| models/customer.py | Customer model and email updates |
| models/transaction_history.py | Transaction registration and defensive copying of history |
| validators.py | Decimal input parsing, financial validation and exception handling |
| main.py | Command-line interface and application execution |
| api/main.py | FastAPI application, HTTP endpoints and in-memory customer and account storage |
| api/schemas.py | Pydantic request and response contracts |
| database/connection.py | Environment configuration, SQLAlchemy engine, session factory and session cleanup |
| database/base.py | Shared declarative base and metadata |
| database/models/ | ORM mappings, foreign keys, bidirectional relationships and model registration for customers, accounts and transactions |
| alembic.ini / alembic/ | Migration configuration, environment and versioned schema changes |
| repositories/ | Abstract persistence contracts and concrete in-memory customer repository |
| .env.example | Database configuration template without real credentials |
| tests/ | Automated test suite |
| docs/ | Technical and testing documentation |
| pytest.ini | Pytest configuration |
| requirements.txt | Application dependencies |
| requirements-dev.txt | Development and application dependencies |

### Getting Started

Clone the repository:

```bash
git clone https://github.com/RaileneCunha/digital-banking-platform.git
```

Navigate to the project directory:

```bash
cd digital-banking-platform
```

To reproduce the latest published version, check out its tag (or switch to `develop` for ongoing development):

```bash
git switch --detach v0.3.0
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows using Git Bash:

```bash
source .venv/Scripts/activate
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install development dependencies (includes application dependencies):

```bash
python -m pip install -r requirements-dev.txt
```

Run the application:

```bash
python -m app.main
```

### Database Configuration

For database connectivity, install and start PostgreSQL, create the `digital_banking` database and a dedicated non-superuser role `banking_app` with access to the database. From the project root (Git Bash, Linux or macOS):

```bash
cp .env.example .env
```

Edit `.env` with your local connection settings and real password. Never commit `.env`; it is ignored by Git. The example file contains placeholders only.

Validate connectivity with a read-only query:

```bash
python -c "from app.database.connection import engine; from sqlalchemy import text; conn = engine.connect(); print(conn.execute(text('SELECT 1')).scalar()); conn.close()"
```

Expected result: `1`. The CLI and REST API still store banking data in memory; ORM models include foreign keys and relationships, and the initial migration has been applied locally; banking data persistence is pending. Unit tests use fictitious environment variables and do not require a running database.

### ORM Relationships (development branch)

- `customers.customer_id` → `accounts.customer_id`: one customer to many accounts.
- `accounts.account_id` → `transactions.account_id`: one account to many transactions.
- `CustomerORM.accounts` ↔ `BankAccountORM.customer` and `BankAccountORM.transactions` ↔ `TransactionORM.account` use `back_populates` to synchronize both sides in memory.
- `TYPE_CHECKING` supports static type analysis; `database/models/__init__.py` imports all models at runtime.

Validate mapper configuration without connecting to PostgreSQL:

```bash
python -c "import app.database.models; from sqlalchemy.orm import configure_mappers; configure_mappers(); print('ORM relationships configured successfully')"
```

The six new unit tests validate foreign key metadata and relationships in memory, not database enforcement or persistence.

### Database Migrations (development branch)

Alembic uses the application engine and `Base.metadata`, with all ORM models registered at runtime. Connection credentials are loaded from the environment, not stored in `alembic.ini`.

For local development only, if the dedicated role lacks schema creation privileges, connect to `digital_banking` as the database administrator and grant:

```sql
GRANT CREATE ON SCHEMA public TO banking_app;
```

The role must already have database access and schema USAGE. Production environments should separate migration and application roles using least privilege.

From the project root on the development branch, with the local database configured:

```bash
alembic upgrade head
alembic current
alembic check
```

Initial revision: `914fcd58a50d`. The migration creates `customers`, `accounts` and `transactions`; Alembic manages `alembic_version`. Customer email is required and limited to 254 characters. Monetary columns use `NUMERIC(15,2)`.

Manual validation on the local PostgreSQL database confirmed table and column creation, three primary keys, two foreign keys, rejection of orphan accounts and transactions (SQLSTATE 23503), downgrade and successful reapplication. `alembic current` reported the revision at head and `alembic check` reported no new upgrade operations.

The downgrade command `alembic downgrade -1` drops the three banking tables and their data. It was tested only after confirming all three tables were empty. Do not run it on populated databases without a reviewed recovery plan and backup.

Three automated tests validate configuration and revision metadata without connecting to PostgreSQL. They do not execute migrations or validate database constraints. The CLI and API still use in-memory storage.

### Repository Pattern (development branch)

`CustomerRepository`, `BankAccountRepository` and `TransactionRepository` define abstract persistence contracts using `ABC` and `@abstractmethod`, without depending on SQLAlchemy. Customer operations are `add`, `find_by_id` and `exists`; account operations additionally include `find_by_customer_id` and `update`. Transaction operations are `add` and `find_by_account_id`.

`InMemoryCustomerRepository` implements the customer contract using a dictionary keyed by customer ID. `add` returns `None`, `find_by_id` returns a domain `Customer` or `None`, and `exists` returns a boolean. Each instance has independent storage. Adding the same ID replaces the existing entry; duplicate prevention is a business-layer responsibility. The transaction contract currently returns `list[dict]` for queries.

Eight unit tests cover abstract contract instantiation rejection, customer insertion and retrieval, missing customer lookup, positive and negative existence checks, and instance isolation. These tests require no database connection. SQLAlchemy repository implementations and integration into the API and CLI remain pending.

### Running the REST API

```bash
python -m uvicorn app.api.main:app --reload
```

Local server: http://127.0.0.1:8000. Interactive documentation: http://127.0.0.1:8000/docs. OpenAPI schema: `/openapi.json`.

| Method | Endpoint | Expected status | Response |
|---|---|---:|---|
| GET | `/` | 200 | Welcome message and API version `0.3.0` |
| GET | `/health` | 200 | `{"status": "healthy"}` |
| POST | `/customers` | 201, 409, 422 | Register customer; duplicate ID or invalid request |
| GET | `/customers/{customer_id}` | 200, 404 | Retrieve customer or report missing customer |
| POST | `/accounts` | 201, 404, 409, 422 | Register account; missing customer, duplicate account or invalid request |
| GET | `/accounts/{account_id}` | 200, 404 | Retrieve account and balance or report missing account |
| POST | `/accounts/{account_id}/deposit` | 200, 400, 404, 422 | Deposit funds and return updated account |
| POST | `/accounts/{account_id}/withdraw` | 200, 400, 404, 422 | Withdraw funds and return updated account |
| GET | `/accounts/{account_id}/balance` | 200, 404 | Retrieve account and current balance |
| GET | `/accounts/{account_id}/statement` | 200, 404 | Retrieve balance and transaction history |

The health endpoint confirms application responsiveness only. Customer endpoints reuse `create_customer()` and `find_customer()`. Both schemas contain `customer_id`, `name` and `email`. Account endpoints reuse `create_account()`, `find_account()`, `account_exists()` and `customer_exists()`. `AccountRequest` contains `account_id` and `customer_id`; `AccountResponse` also includes `balance`, serialized as a string (initially `"0.00"`). Customer and account data are stored in memory, separately from the CLI. Financial endpoints locate the account and delegate deposits and withdrawals to `BankAccount`. `TransactionRequest` accepts `amount: Decimal`; send monetary values as strings, for example `{"amount": "150.125"}`. A successful deposit into an empty account returns `AccountResponse` with balance `"150.13"`. Rejected operations return generic errors (400); missing accounts return 404 and invalid request bodies return 422. The balance endpoint also returns `AccountResponse`. Error responses 400, 404 and 409 are not explicitly declared in OpenAPI.

The statement endpoint uses `StatementResponse` with `account_id`, `balance` and `transactions: list[TransactionResponse]`. Each transaction contains `type` and `amount`. It reads `BankAccount.history`, preserves transaction order, returns an empty list for accounts without transactions and returns 404 for missing accounts.

### Application Menu

```text
1 - Register customer
2 - Create account
3 - Deposit
4 - Withdraw
5 - Check balance
6 - Bank statement
7 - Exit
```

### Manual Integration Testing

The application has undergone manual integration and regression testing to validate financial operations, customer management, account management, exception handling and business rules.

| Test suite | Scenarios | Passed |
|---|---:|---:|
| Banking Core | 11 | 11 |
| Customer and Account Management | 18 | 18 |
| Exception Handling | 13 | 13 |
| Code Refactoring and Regression | 8 | 8 |
| Object-Oriented Banking Integration | 7 | 7 |
| Transaction history refactoring (statement smoke test) | 1 | 1 |
| Decimal monetary operations (CLI integration) | 1 | 1 |
| v0.2.0 CLI regression smoke test | 1 | 1 |
| REST API foundation (root and health) | 2 | 2 |
| Customer REST API (DBP-020) | 5 | 5 |
| Bank account REST API (DBP-021, including customer setup) | 7 | 7 |
| Financial Operations REST API (DBP-022) | 10 | 10 |
| Transaction Statement REST API (DBP-023) | 3 | 3 |
| PostgreSQL connectivity (SELECT 1) | 1 | 1 |
| **Total** | **88** | **88** |

Manual test pass rate: 100%.

These results represent 88 previously counted manual scenarios. The additional migration and repository validations described above are recorded separately, without changing the historical count.

### Automated Testing

The project includes 112 automated tests implemented using Pytest.

| Module | Tests | Passed | Statement Coverage |
|---|---:|---:|---:|
| Banking | 2 | 2 | 100% |
| BankAccount model | 31 | 31 | 100% |
| Customer model | 2 | 2 | 100% |
| Customers | 6 | 6 | 100% |
| Accounts | 7 | 7 | 100% |
| TransactionHistory | 3 | 3 | 100% |
| Validators | 8 | 8 | 100% |
| Main | 0 | 0 | 0% |
| REST API | 26 | 26 | 100% |
| Database connection | 3 | 3 | 100% |
| ORM models | 13 | 13 | Not individually reported |
| Alembic migration metadata | 3 | 3 | Outside app coverage scope |
| Repositories | 8 | 8 | Not individually reported |
| **Total** | **112** | **112** | **76%** |

Automated test pass rate: 100%. Individual coverage values in the table are historical except Validators; the total is current.

Last regression validation: December 27, 2026 (112 passed in 8.22s, with local .env loading disabled).

### Testing Techniques

- Unit testing
- Assertions
- Test parametrization
- Fixtures
- Monkeypatch
- Input simulation
- Business rule validation
- Exception handling validation
- Mutable data validation
- Deep copy validation
- Read-only property validation
- Object independence validation
- TransactionHistory registration, defensive copying and instance independence
- Decimal precision, rounding and rejection of unnormalizable amounts
- Statement coverage measurement
- HTTP endpoint testing with TestClient (status codes and JSON responses)
- Automatic fixture for customer and account data isolation before and after each test
- Validation of duplicate IDs, missing customers and accounts, invalid email requests and missing required fields
- Financial endpoint integration tests covering successful operations, rounding, rejected operations and unchanged balances after rejection

- Statement endpoint tests covering ordered transaction history, empty statements and missing accounts
- Database engine and session factory validation, environment isolation with monkeypatch and session cleanup verification with mocks
- Abstract contract exception testing with `pytest.raises(TypeError)`
- Repository behavior and instance isolation testing using Arrange, Act, Assert
- ORM metadata, column constraints and instance attribute validation
- Foreign key target validation, relationship collection membership and bidirectional object identity tests in memory

### Running Automated Tests

Run the complete test suite:

```bash
python -m pytest
```

Run the suite without loading the local `.env` (Git Bash, Linux or macOS):

```bash
PYTHON_DOTENV_DISABLED=1 python -m pytest --cov=app --cov-report=term-missing
```

Run tests in verbose mode:

```bash
python -m pytest -v
```

Run tests for a specific module:

```bash
python -m pytest tests/test_banking.py -v
```

### Code Coverage

Generate a coverage report:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

Generate an HTML coverage report:

```bash
python -m pytest --cov=app --cov-report=html
```

Current aggregate coverage (December 27, 2026). The table below retains the previous module breakdown (December 22–24) for reference; only the validators row and aggregate were supplied in the latest report. Individual repository coverage is not available. The historical ORM aggregate is inferred, not a current measurement. Coverage scope is `app`, excluding Alembic scripts.

| Module | Statements | Missing | Coverage |
|---|---:|---:|---:|
| __init__.py | 0 | 0 | 100% |
| accounts.py | 21 | 0 | 100% |
| banking.py | 13 | 0 | 100% |
| customers.py | 16 | 0 | 100% |
| main.py | 91 | 91 | 0% |
| models/__init__.py | 0 | 0 | 100% |
| models/bank_account.py | 42 | 0 | 100% |
| models/customer.py | 7 | 0 | 100% |
| models/transaction_history.py | 10 | 0 | 100% |
| validators.py | 12 | 0 | 100% |
| api/__init__.py | 0 | 0 | 100% |
| api/main.py | 73 | 0 | 100% |
| api/schemas.py | 26 | 0 | 100% |
| database/__init__.py | 0 | 0 | 100% |
| database/connection.py | 18 | 0 | 100% |
| ORM modules (inferred aggregate difference) | 38 | 0 | 100% |
| **Historical total / Total histórico (24/12)** | **367** | **91** | **75%** |

**Current aggregate / Consolidado atual (27/12):** 421 statements / instruções, 101 missing / não cobertas, 320 covered / cobertas, 76% coverage / cobertura.

The command-line interface is not yet covered by automated tests.

Full statement coverage does not guarantee the absence of defects or complete coverage of all possible scenarios.

### Technical Documentation

- [Banking Core Tests](docs/banking-core-tests.md)
- [Customer and Account Management Tests](docs/customer-account-management-tests.md)
- [Automated Testing and Code Coverage](docs/automated-testing.md)

### Current Limitations

- In-memory data storage
- Repository contracts and in-memory customer implementation are not yet integrated into the API or CLI; SQLAlchemy repositories are pending
- Database connectivity, ORM mappings and initial migration implemented; banking data persistence and automated database integration tests are pending
- No authentication or authorization
- No explicit monetary limits or accumulated balance precision policy beyond the default Decimal context
- Additional business-layer financial validation required
- No automated command-line interface testing
- REST API supports deposits, withdrawals and balance consultation, and transaction statement retrieval, but not transfers
- Generic financial rejection messages because domain methods return boolean results
- Customer email exposed by the API without authentication; not suitable for real customer data
- In-memory customer and account storage has no concurrency guarantees
- No automated CI/CD pipeline
- No production deployment

This project is an educational banking simulation and is not intended for production financial operations.

### Roadmap

- [x] Core banking operations
- [x] Financial transaction history
- [x] Command-line interface
- [x] Customer management
- [x] Bank account management
- [x] Multiple customers and bank accounts
- [x] Duplicate identifier prevention
- [x] Financial operations by account
- [x] Manual integration testing
- [x] Financial input validation
- [x] Exception handling
- [x] Code refactoring
- [x] Modularization
- [x] Automated unit testing
- [x] Test parametrization and fixtures
- [x] Code coverage measurement
- [x] Technical testing documentation
- [ ] Automated CLI testing
- [x] Initial pre-release (v0.1.0)
- [x] Publish second pre-release (v0.2.0)
- [x] Publish third pre-release (v0.3.0)
- [ ] First stable release
- [x] Object-oriented programming
- [x] Bank account balance encapsulation
- [x] Object-oriented banking integration
- [x] Transaction history encapsulation and defensive copying
- [x] Decimal-based monetary calculations
- [x] Transaction history composition and delegation (DBP-018)
- [x] REST API foundation with FastAPI (DBP-019)
- [x] Customer REST API and validation (DBP-020)
- [x] Bank account REST API and validation (DBP-021)
- [x] Deposits, withdrawals and balance consultation through REST API (DBP-022)
- [x] Transaction statement REST API (DBP-023)
- [x] PostgreSQL connection and session management
- [ ] PostgreSQL integration with banking operations
- [x] Initial SQLAlchemy ORM mappings and unit tests
- [x] ORM relationships and foreign keys
- [x] Initial database migrations with Alembic
- [x] Repository contracts and in-memory customer repository
- [ ] SQLAlchemy repository implementations and application integration
- [ ] Automated PostgreSQL integration tests
- [ ] Authentication and authorization
- [ ] Clean Architecture
- [ ] Domain-Driven Design (DDD)
- [ ] CQRS
- [ ] Redis integration
- [ ] Docker containerization
- [ ] CI/CD pipeline
- [ ] Cloud deployment
- [ ] Monitoring and observability

### Development Workflow

The project follows a branch-based development workflow:

- `main`: Published releases (including pre-releases)
- `develop`: Development integration
- `feature/*`: Feature implementation
- `release/*`: Release preparation and final validation

Development activities follow the workflow:

```text
Feature Implementation
        |
        v
Automated Testing
        |
        v
Code Review
        |
        v
Pull Request
        |
        v
Develop Integration
        |
        v
Release Preparation and Publication
```

### Commit Standards

The project follows Conventional Commits:

| Prefix | Purpose |
|---|---|
| feat | New functionality |
| fix | Bug fixes |
| refactor | Code restructuring |
| test | Automated testing |
| docs | Documentation |
| chore | Configuration and maintenance |

### Author

**Railene Cunha**

Software Developer | Python Backend Development

[GitHub Profile](https://github.com/RaileneCunha)

---

## Português

### Visão Geral

Digital Banking Platform é uma aplicação bancária desenvolvida em Python, com o objetivo de simular operações financeiras e demonstrar práticas de engenharia de software backend.

O projeto é desenvolvido de forma incremental, com foco em regras de negócio, arquitetura modular, integridade dos dados, testes automatizados, tratamento de exceções, qualidade de código, manutenibilidade e controle de versão.

### Status do Projeto

- Última versão publicada: 0.3.0
- Status: Em desenvolvimento — Repository Pattern
- Etapa atual: contratos de repositório e repositório de clientes em memória
- Testes automatizados: 112 aprovados
- Cobertura geral de instruções: 76%
- Cobertura de instruções dos modelos BankAccount e TransactionHistory: 100% (relatório anterior)

As métricas atuais descrevem o código em desenvolvimento; as releases publicadas mantêm seus indicadores históricos.

### Histórico de Releases

| Versão | Marco | Testes automatizados aprovados | Cobertura de instruções | Classificação |
|---|---|---:|---:|---|
| v0.1.0 | Versão inicial | 54 | 51% | Pré-release publicada |
| v0.2.0 | Arquitetura bancária orientada a objetos | 59 | 57% | Pré-release publicada |
| v0.3.0 | API REST e conexão com banco de dados | 88 | 72% | Pré-release publicada |

Principais mudanças da v0.2.0: modelos de clientes e contas orientados a objetos, saldo somente para leitura, histórico encapsulado, cálculos monetários com Decimal e composição e delegação do histórico de transações.

Principais mudanças da v0.3.0: endpoints REST com FastAPI para clientes, contas e operações financeiras, schemas Pydantic, documentação OpenAPI, infraestrutura de conexão PostgreSQL e gerenciamento de sessões SQLAlchemy. Os dados bancários permanecem em memória.

### Funcionalidades

- Modelos de clientes e contas bancárias orientados a objetos
- Saldo bancário somente para leitura por meio de uma propriedade
- Cadastro e gerenciamento de clientes
- Múltiplas contas bancárias por cliente
- Busca de clientes e contas
- Prevenção de identificadores duplicados
- Validação da existência de clientes
- Validação e processamento de depósitos
- Validação e processamento de saques
- Cálculos monetários com Decimal, duas casas decimais e arredondamento ROUND_HALF_UP
- Rejeição de valores arredondados para zero ou que não podem ser normalizados
- Saldos independentes por conta
- Históricos de transações independentes por composição de objetos
- Histórico de transações encapsulado com cópias profundas defensivas
- Consulta de saldo disponível
- Geração de extrato bancário
- Registro de transações financeiras
- Totalização de depósitos e saques
- Interface de linha de comando (CLI)
- Validação das regras de negócio
- Validação de entradas financeiras
- Tratamento de exceções
- Rejeição de entradas financeiras inválidas, negativas, iguais a zero e não finitas
- Nova solicitação automática após entradas inválidas
- Reutilização da lógica de seleção de contas
- Testes unitários automatizados
- Análise de cobertura de instruções
- Fundamentos da API REST com FastAPI e endpoints de boas-vindas e saúde
- Cadastro e consulta de clientes pela API REST
- Schemas Pydantic separados para entrada e saída, com validação de e-mail
- Reutilização das regras de negócio de clientes e tratamento de erros HTTP (404, 409, 422)
- Cadastro e consulta de contas bancárias pela API REST
- Schemas de contas para entrada e saída, com saldo Decimal serializado como string
- Validação de contas duplicadas e existência de clientes
- Depósitos, saques e consulta de saldo pela API REST
- Schema de transações com Decimal e reutilização das regras financeiras de BankAccount
- Tratamento de erros HTTP para operações rejeitadas (400), contas inexistentes (404) e requisições inválidas (422)
- Consulta de extrato pela API REST com schemas de resposta aninhados e valores Decimal serializados como strings
- Documentação interativa OpenAPI (Swagger UI)
- Infraestrutura de conexão PostgreSQL com SQLAlchemy e Psycopg
- Configuração por variáveis de ambiente e fechamento automático de sessões
- Base declarativa compartilhada do SQLAlchemy e mapeamentos iniciais CustomerORM, BankAccountORM e TransactionORM
- Testes de metadados e instâncias ORM sem banco em execução
- Mapeamento de chaves estrangeiras de contas para clientes e de transações para contas
- Relacionamentos ORM bidirecionais um-para-muitos com `relationship()` e `back_populates`
- Mapeamento obrigatório do e-mail do cliente (`VARCHAR(254)`)
- Migração inicial Alembic com chaves primárias e estrangeiras no PostgreSQL
- Testes automatizados de configuração e revisões sem conexão com o banco
- Contratos abstratos de repositórios de clientes, contas e transações
- Repositório de clientes em memória com dicionário independente por instância

As entradas monetárias são convertidas diretamente de strings para `Decimal`. Depósitos e saques são normalizados para duas casas decimais com `ROUND_HALF_UP` antes da atualização do saldo; os saques são comparados ao saldo disponível após a normalização.

Cada `BankAccount` cria sua própria instância de `TransactionHistory` e delega a ela o registro e a consulta de transações. A propriedade `BankAccount.history` continua retornando uma cópia profunda independente. A função redundante `get_statement()` foi removida; a CLI agora acessa diretamente a propriedade.

### Tecnologias e Ferramentas

| Tecnologia | Finalidade |
|---|---|
| Python 3.13 | Desenvolvimento backend |
| FastAPI 0.168.1 | Framework de API REST |
| Uvicorn | Servidor ASGI |
| PostgreSQL | Banco relacional; infraestrutura de conexão e esquema migrado |
| SQLAlchemy 2.1.10 | Engine, gerenciamento de sessões e mapeamento ORM |
| Psycopg 3.3.10 | Driver PostgreSQL |
| Alembic 1.20.1 | Versionamento do esquema e migrações de banco de dados |
| python-dotenv | Carregamento de variáveis de ambiente locais |
| Pydantic | Schemas de entrada e saída e validação de e-mail |
| TestClient | Testes de endpoints HTTP |
| Decimal (biblioteca padrão) | Aritmética monetária decimal |
| Pytest 9.2.0 | Testes automatizados |
| Pytest-cov 7.1.0 | Integração da cobertura de código |
| Coverage 7.18.0 | Medição da cobertura de instruções |
| Git | Controle de versão |
| GitHub | Gerenciamento de repositório e colaboração |
| Visual Studio Code | Ambiente de desenvolvimento |
| Virtualenv (venv) | Isolamento de dependências |

### Práticas de Engenharia de Software

- Programação orientada a objetos (POO)
- Encapsulamento do saldo e do histórico de transações
- Cópias defensivas de dados mutáveis das transações
- Normalização monetária centralizada no modelo de conta bancária
- Arquitetura modular
- Princípio da Responsabilidade Única (SRP), composição de objetos e delegação de métodos
- Fundamentos do Repository Pattern e do Princípio da Inversão de Dependência (DIP)
- Classes abstratas (`ABC`) e `@abstractmethod`
- Anotações de tipos (Type Hints)
- Documentação de funções com docstrings
- DRY (Don't Repeat Yourself)
- Programação defensiva
- Tratamento de exceções
- Refatoração de código
- Testes unitários
- Parametrização de testes
- Fixtures
- Monkeypatch
- Mocks e configuração por variáveis de ambiente
- Gerenciamento do ciclo de vida das sessões
- Separação entre modelos de domínio e mapeamentos ORM
- Importações para análise de tipos com `TYPE_CHECKING` e registro centralizado dos modelos em tempo de execução
- Análise de cobertura de código
- Revisão de código
- Branches de funcionalidades
- Pull Requests
- Conventional Commits

### Estrutura do Projeto

```text
digital-banking-platform/
├── alembic/
│   ├── versions/
│   │   └── 914fcd58a50d_create_initial_banking_tables.py
│   ├── env.py
│   ├── README
│   └── script.py.mako
├── app/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   └── schemas.py
│   ├── accounts.py
│   ├── banking.py
│   ├── customers.py
│   ├── database/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── connection.py
│   │   └── models/
│   │       ├── __init__.py
│   │       ├── bank_account.py
│   │       ├── customer.py
│   │       └── transaction.py
│   ├── main.py
│   ├── validators.py
│   ├── repositories/
│   │   ├── __init__.py
│   │   ├── customer_repository.py
│   │   ├── bank_account_repository.py
│   │   ├── transaction_repository.py
│   │   └── in_memory_customer_repository.py
│   └── models/
│       ├── __init__.py
│       ├── bank_account.py
│       ├── customer.py
│       └── transaction_history.py
├── tests/
│   ├── test_accounts.py
│   ├── test_api.py
│   ├── test_bank_account_model.py
│   ├── test_banking.py
│   ├── test_customer_model.py
│   ├── test_customers.py
│   ├── test_database_connection.py
│   ├── test_database_migrations.py
│   ├── test_orm_models.py
│   ├── test_repositories.py
│   ├── test_transaction_history.py
│   └── test_validators.py
├── docs/
│   ├── banking-core-tests.md
│   ├── customer-account-management-tests.md
│   └── automated-testing.md
├── .env.example
├── .gitignore
├── alembic.ini
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

### Responsabilidades dos Módulos

| Módulo | Responsabilidade |
|---|---|
| customers.py | Cadastro, busca e validação de clientes |
| accounts.py | Criação, busca e validação de contas bancárias |
| banking.py | Totalização de depósitos e saques com Decimal |
| models/bank_account.py | Modelo de conta, saldo encapsulado, normalização monetária, depósitos, saques e delegação ao TransactionHistory |
| models/customer.py | Modelo de cliente e atualização de e-mail |
| models/transaction_history.py | Registro de transações e cópias defensivas do histórico |
| validators.py | Conversão de entradas para Decimal, validação financeira e tratamento de exceções |
| main.py | Interface de linha de comando e execução da aplicação |
| api/main.py | Aplicação FastAPI, endpoints HTTP e armazenamento de clientes e contas em memória |
| api/schemas.py | Contratos Pydantic de entrada e saída |
| database/connection.py | Configuração de ambiente, engine SQLAlchemy, fábrica de sessões e fechamento de sessões |
| database/base.py | Base declarativa e metadados compartilhados |
| database/models/ | Mapeamentos ORM, chaves estrangeiras, relacionamentos bidirecionais e registro dos modelos de clientes, contas e transações |
| alembic.ini / alembic/ | Configuração, ambiente e alterações versionadas do esquema |
| repositories/ | Contratos abstratos de persistência e repositório concreto de clientes em memória |
| .env.example | Modelo de configuração sem credenciais reais |
| tests/ | Suíte de testes automatizados |
| docs/ | Documentação técnica e de testes |
| pytest.ini | Configuração do Pytest |
| requirements.txt | Dependências da aplicação |
| requirements-dev.txt | Dependências de desenvolvimento e da aplicação |

### Como Executar

Clone o repositório:

```bash
git clone https://github.com/RaileneCunha/digital-banking-platform.git
```

Acesse o diretório do projeto:

```bash
cd digital-banking-platform
```

Para reproduzir a última versão publicada, acesse sua tag (ou utilize `develop` para acompanhar o desenvolvimento):

```bash
git switch --detach v0.3.0
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows utilizando Git Bash:

```bash
source .venv/Scripts/activate
```

No Linux ou macOS:

```bash
source .venv/bin/activate
```

Instale as dependências de desenvolvimento (inclui as dependências da aplicação):

```bash
python -m pip install -r requirements-dev.txt
```

Execute a aplicação:

```bash
python -m app.main
```

### Configuração do Banco de Dados

Para validar a conexão, instale e inicie o PostgreSQL, crie o banco `digital_banking` e um usuário dedicado `banking_app`, sem privilégios de superusuário, com acesso ao banco. Na raiz do projeto (Git Bash, Linux ou macOS):

```bash
cp .env.example .env
```

Edite o `.env` com as configurações locais e a senha real. Nunca versione o `.env`; ele é ignorado pelo Git. O arquivo de exemplo contém apenas valores de referência.

Valide a conexão com uma consulta somente de leitura:

```bash
python -c "from app.database.connection import engine; from sqlalchemy import text; conn = engine.connect(); print(conn.execute(text('SELECT 1')).scalar()); conn.close()"
```

Resultado esperado: `1`. A CLI e a API REST ainda armazenam dados bancários em memória; os modelos ORM incluem chaves estrangeiras e relacionamentos, e a migração inicial foi aplicada localmente; a persistência bancária permanece pendente. Os testes unitários utilizam variáveis fictícias e não exigem um banco em execução.

### Relacionamentos ORM (branch de desenvolvimento)

- `customers.customer_id` → `accounts.customer_id`: um cliente para várias contas.
- `accounts.account_id` → `transactions.account_id`: uma conta para várias transações.
- `CustomerORM.accounts` ↔ `BankAccountORM.customer` e `BankAccountORM.transactions` ↔ `TransactionORM.account` utilizam `back_populates` para sincronizar os dois lados em memória.
- `TYPE_CHECKING` auxilia na análise estática de tipos; `database/models/__init__.py` importa todos os modelos em tempo de execução.

Valide a configuração dos mapeamentos sem conectar ao PostgreSQL:

```bash
python -c "import app.database.models; from sqlalchemy.orm import configure_mappers; configure_mappers(); print('ORM relationships configured successfully')"
```

Os seis novos testes unitários validam metadados das chaves estrangeiras e relacionamentos em memória, não a aplicação das restrições no banco ou a persistência.

### Migrações de Banco de Dados (branch de desenvolvimento)

O Alembic utiliza a engine da aplicação e `Base.metadata`, com todos os modelos ORM registrados em tempo de execução. As credenciais são carregadas do ambiente, não armazenadas no `alembic.ini`.

Somente para desenvolvimento local, caso o usuário dedicado não possua permissão de criação no esquema, conecte-se ao banco `digital_banking` como administrador e conceda:

```sql
GRANT CREATE ON SCHEMA public TO banking_app;
```

O usuário já deve possuir acesso ao banco e permissão USAGE no esquema. Em produção, devem ser separados os usuários de migração e aplicação, seguindo o princípio do menor privilégio.

Na raiz do projeto, na branch de desenvolvimento, com o banco local configurado:

```bash
alembic upgrade head
alembic current
alembic check
```

Revisão inicial: `914fcd58a50d`. A migração cria `customers`, `accounts` e `transactions`; o Alembic gerencia `alembic_version`. O e-mail do cliente é obrigatório e limitado a 254 caracteres. As colunas monetárias utilizam `NUMERIC(15,2)`.

A validação manual no PostgreSQL local confirmou a criação de tabelas e colunas, três chaves primárias, duas chaves estrangeiras, rejeição de contas e transações órfãs (SQLSTATE 23503), downgrade e reaplicação bem-sucedida. O `alembic current` confirmou a revisão head e o `alembic check` não detectou novas operações de upgrade.

O comando `alembic downgrade -1` remove as três tabelas bancárias e seus dados. Foi testado somente após confirmar que as três tabelas estavam vazias. Não execute em bancos com dados sem backup e plano de recuperação revisado.

Três testes automatizados validam a configuração e os metadados das revisões sem conexão com PostgreSQL. Eles não executam migrações nem validam restrições no banco. A CLI e a API continuam utilizando armazenamento em memória.

### Repository Pattern (branch de desenvolvimento)

`CustomerRepository`, `BankAccountRepository` e `TransactionRepository` definem contratos abstratos de persistência com `ABC` e `@abstractmethod`, sem depender do SQLAlchemy. As operações de clientes são `add`, `find_by_id` e `exists`; as de contas incluem também `find_by_customer_id` e `update`. As operações de transações são `add` e `find_by_account_id`.

`InMemoryCustomerRepository` implementa o contrato de clientes com um dicionário indexado pelo ID. `add` retorna `None`, `find_by_id` retorna um objeto de domínio `Customer` ou `None`, e `exists` retorna um booleano. Cada instância possui armazenamento independente. Adicionar o mesmo ID substitui o registro existente; a prevenção de duplicidade é responsabilidade da camada de negócio. O contrato de transações retorna provisoriamente `list[dict]` nas consultas.

Oito testes unitários validam a rejeição da instanciação dos contratos abstratos, cadastro e recuperação de clientes, consulta inexistente, verificações positivas e negativas de existência e isolamento entre instâncias. Esses testes não exigem conexão com o banco. As implementações SQLAlchemy e a integração dos repositórios à API e à CLI permanecem pendentes.

### Executando a API REST

```bash
python -m uvicorn app.api.main:app --reload
```

Servidor local: http://127.0.0.1:8000. Documentação interativa: http://127.0.0.1:8000/docs. Esquema OpenAPI: `/openapi.json`.

| Método | Endpoint | Status esperado | Resposta |
|---|---|---:|---|
| GET | `/` | 200 | Mensagem de boas-vindas e versão da API `0.3.0` |
| GET | `/health` | 200 | `{"status": "healthy"}` |
| POST | `/customers` | 201, 409, 422 | Cadastrar cliente; ID duplicado ou requisição inválida |
| GET | `/customers/{customer_id}` | 200, 404 | Consultar cliente ou informar ausência |
| POST | `/accounts` | 201, 404, 409, 422 | Cadastrar conta; cliente inexistente, conta duplicada ou requisição inválida |
| GET | `/accounts/{account_id}` | 200, 404 | Consultar conta e saldo ou informar ausência |
| POST | `/accounts/{account_id}/deposit` | 200, 400, 404, 422 | Depositar e retornar a conta atualizada |
| POST | `/accounts/{account_id}/withdraw` | 200, 400, 404, 422 | Sacar e retornar a conta atualizada |
| GET | `/accounts/{account_id}/balance` | 200, 404 | Consultar conta e saldo atual |
| GET | `/accounts/{account_id}/statement` | 200, 404 | Consultar saldo e histórico de transações |

O endpoint de saúde confirma apenas que a aplicação responde. Os endpoints de clientes reutilizam `create_customer()` e `find_customer()`. Ambos os schemas contêm `customer_id`, `name` e `email`. Os endpoints de contas reutilizam `create_account()`, `find_account()`, `account_exists()` e `customer_exists()`. `AccountRequest` contém `account_id` e `customer_id`; `AccountResponse` inclui também `balance`, serializado como string (inicialmente `"0.00"`). Os dados de clientes e contas ficam em memória, separados da CLI. Os endpoints financeiros localizam a conta e delegam depósitos e saques a `BankAccount`. `TransactionRequest` recebe `amount: Decimal`; envie valores monetários como strings, por exemplo `{"amount": "150.125"}`. Um depósito bem-sucedido em uma conta sem saldo retorna `AccountResponse` com saldo `"150.13"`. Operações rejeitadas retornam erros genéricos (400); contas inexistentes retornam 404 e corpos de requisição inválidos retornam 422. O endpoint de saldo também retorna `AccountResponse`. As respostas de erro 400, 404 e 409 não estão declaradas explicitamente no OpenAPI.

O endpoint de extrato utiliza `StatementResponse` com `account_id`, `balance` e `transactions: list[TransactionResponse]`. Cada transação contém `type` e `amount`. A consulta utiliza `BankAccount.history`, preserva a ordem das transações, retorna uma lista vazia para contas sem movimentações e retorna 404 para contas inexistentes.

### Menu da Aplicação

```text
1 - Register customer
2 - Create account
3 - Deposit
4 - Withdraw
5 - Check balance
6 - Bank statement
7 - Exit
```

### Testes Manuais de Integração

A aplicação passou por testes manuais de integração e regressão para validar operações financeiras, gerenciamento de clientes, gerenciamento de contas, tratamento de exceções e regras de negócio.

| Conjunto de testes | Cenários | Aprovados |
|---|---:|---:|
| Operações bancárias fundamentais | 11 | 11 |
| Gerenciamento de clientes e contas | 18 | 18 |
| Tratamento de exceções | 13 | 13 |
| Refatoração e regressão | 8 | 8 |
| Integração bancária orientada a objetos | 7 | 7 |
| Refatoração do histórico (teste de integração do extrato) | 1 | 1 |
| Operações monetárias com Decimal (integração CLI) | 1 | 1 |
| Teste manual de regressão da CLI para v0.2.0 | 1 | 1 |
| Fundamentos da API REST (rota principal e saúde) | 2 | 2 |
| API REST de clientes (DBP-020) | 5 | 5 |
| API REST de contas (DBP-021, incluindo cadastro inicial do cliente) | 7 | 7 |
| API REST de operações financeiras (DBP-022) | 10 | 10 |
| API REST de extrato bancário (DBP-023) | 3 | 3 |
| Conectividade PostgreSQL (SELECT 1) | 1 | 1 |
| **Total** | **88** | **88** |

Taxa de aprovação dos testes manuais: 100%.

Os resultados representam 88 cenários manuais contabilizados anteriormente. As validações adicionais de migração e repositório descritas acima são registradas separadamente, sem alterar a contagem histórica.

### Testes Automatizados

O projeto possui 112 testes automatizados implementados utilizando Pytest.

| Módulo | Testes | Aprovados | Cobertura de instruções |
|---|---:|---:|---:|
| Banking | 2 | 2 | 100% |
| Modelo BankAccount | 31 | 31 | 100% |
| Modelo Customer | 2 | 2 | 100% |
| Customers | 6 | 6 | 100% |
| Accounts | 7 | 7 | 100% |
| TransactionHistory | 3 | 3 | 100% |
| Validators | 8 | 8 | 100% |
| Main | 0 | 0 | 0% |
| API REST | 26 | 26 | 100% |
| Conexão com banco de dados | 3 | 3 | 100% |
| Modelos ORM | 13 | 13 | Não detalhada no relatório recebido |
| Metadados de migrações Alembic | 3 | 3 | Fora do escopo de cobertura de app |
| Repositórios | 8 | 8 | Não detalhada no relatório recebido |
| **Total** | **112** | **112** | **76%** |

Taxa de aprovação dos testes automatizados: 100%. Os valores individuais de cobertura da tabela são históricos, exceto Validators; o total é atual.

Última validação de regressão: 27/12/2026 (112 testes aprovados em 8,22 s, com carregamento do .env local desabilitado).

### Técnicas de Teste

- Testes unitários
- Asserções
- Parametrização de testes
- Fixtures
- Monkeypatch
- Simulação de entradas de dados
- Validação de regras de negócio
- Validação do tratamento de exceções
- Validação de dados mutáveis
- Validação de cópias profundas (Deep Copy)
- Validação de propriedade somente para leitura
- Validação da independência entre objetos
- Registro, cópias defensivas e independência de instâncias de TransactionHistory
- Validação da precisão decimal, arredondamento e rejeição de valores não normalizáveis
- Medição da cobertura de instruções
- Testes de endpoints HTTP com TestClient (códigos de status e respostas JSON)
- Fixture automática para isolamento dos dados de clientes e contas antes e depois de cada teste
- Validação de IDs duplicados, clientes e contas inexistentes, e-mail inválido e campos obrigatórios ausentes
- Testes de integração dos endpoints financeiros, incluindo sucesso, arredondamento, rejeições e preservação do saldo após rejeição

- Testes do endpoint de extrato com histórico ordenado, extrato vazio e conta inexistente
- Validação da engine e fábrica de sessões, isolamento de ambiente com monkeypatch e verificação do fechamento da sessão com mocks
- Testes de exceções dos contratos abstratos com `pytest.raises(TypeError)`
- Testes de comportamento e isolamento dos repositórios com Arrange, Act, Assert
- Validação de metadados ORM, restrições de colunas e atributos de instâncias
- Validação dos destinos das chaves estrangeiras, pertencimento às coleções e identidade de objetos em relacionamentos bidirecionais em memória

### Executando os Testes Automatizados

Execute toda a suíte de testes:

```bash
python -m pytest
```

Execute a suíte sem carregar o `.env` local (Git Bash, Linux ou macOS):

```bash
PYTHON_DOTENV_DISABLED=1 python -m pytest --cov=app --cov-report=term-missing
```

Execute os testes em modo detalhado:

```bash
python -m pytest -v
```

Execute os testes de um módulo específico:

```bash
python -m pytest tests/test_banking.py -v
```

### Cobertura de Código

Gere o relatório de cobertura:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

Gere o relatório de cobertura em HTML:

```bash
python -m pytest --cov=app --cov-report=html
```

Cobertura consolidada atual (27/12/2026). A tabela mantém a distribuição anterior (22–24/12) para referência; apenas a linha de validators e o total foram fornecidos na última execução. A cobertura individual dos repositórios não está disponível. O agregado histórico ORM é inferido, não uma medição atual. O escopo de cobertura é `app`, excluindo os scripts Alembic.

| Módulo | Instruções | Não cobertas | Cobertura |
|---|---:|---:|---:|
| __init__.py | 0 | 0 | 100% |
| accounts.py | 21 | 0 | 100% |
| banking.py | 13 | 0 | 100% |
| customers.py | 16 | 0 | 100% |
| main.py | 91 | 91 | 0% |
| models/__init__.py | 0 | 0 | 100% |
| models/bank_account.py | 42 | 0 | 100% |
| models/customer.py | 7 | 0 | 100% |
| models/transaction_history.py | 10 | 0 | 100% |
| validators.py | 12 | 0 | 100% |
| api/__init__.py | 0 | 0 | 100% |
| api/main.py | 73 | 0 | 100% |
| api/schemas.py | 26 | 0 | 100% |
| database/__init__.py | 0 | 0 | 100% |
| database/connection.py | 18 | 0 | 100% |
| Módulos ORM (diferença consolidada inferida) | 38 | 0 | 100% |
| **Historical total / Total histórico (24/12)** | **367** | **91** | **75%** |

**Current aggregate / Consolidado atual (27/12):** 421 statements / instruções, 101 missing / não cobertas, 320 covered / cobertas, 76% coverage / cobertura.

A interface de linha de comando ainda não possui cobertura de testes automatizados.

A cobertura integral das instruções não garante a ausência de defeitos nem a validação de todos os cenários possíveis.

### Documentação Técnica

- [Testes das operações bancárias](docs/banking-core-tests.md)
- [Testes de gerenciamento de clientes e contas](docs/customer-account-management-tests.md)
- [Testes automatizados e cobertura de código](docs/automated-testing.md)

### Limitações Atuais

- Armazenamento de dados em memória
- Contratos e repositório de clientes em memória ainda não integrados à API ou CLI; repositórios SQLAlchemy pendentes
- Conectividade, mapeamentos ORM e migração inicial implementados; persistência bancária e testes automatizados de integração com o banco pendentes
- Ausência de autenticação e autorização
- Ausência de limites monetários explícitos e de política de precisão para saldos acumulados além do contexto padrão de Decimal
- Necessidade de validações financeiras adicionais na camada de negócio
- Ausência de testes automatizados da interface CLI
- API REST oferece depósitos, saques e consulta de saldo, e consulta de extrato, mas ainda não oferece transferências
- Mensagens genéricas de rejeição financeira, pois os métodos de domínio retornam valores booleanos
- E-mail de clientes exposto pela API sem autenticação; inadequado para dados reais
- Armazenamento de clientes e contas em memória sem garantias de concorrência
- Ausência de pipeline automatizado de CI/CD
- Ausência de deploy em produção

Este projeto é uma simulação bancária educacional e não se destina à realização de operações financeiras em produção.

### Roadmap

- [x] Operações bancárias fundamentais
- [x] Histórico de transações financeiras
- [x] Interface de linha de comando
- [x] Gerenciamento de clientes
- [x] Gerenciamento de contas bancárias
- [x] Múltiplos clientes e contas bancárias
- [x] Prevenção de identificadores duplicados
- [x] Operações financeiras por conta
- [x] Testes manuais de integração
- [x] Validação de entradas financeiras
- [x] Tratamento de exceções
- [x] Refatoração de código
- [x] Modularização
- [x] Testes unitários automatizados
- [x] Parametrização de testes e fixtures
- [x] Medição de cobertura de código
- [x] Documentação técnica de testes
- [ ] Testes automatizados da interface CLI
- [x] Pré-release inicial (v0.1.0)
- [x] Publicar segunda pré-release (v0.2.0)
- [x] Publicar terceira pré-release (v0.3.0)
- [ ] Primeira versão estável
- [x] Programação orientada a objetos
- [x] Encapsulamento do saldo bancário
- [x] Integração bancária orientada a objetos
- [x] Encapsulamento do histórico de transações e cópias defensivas
- [x] Cálculos monetários utilizando Decimal
- [x] Composição e delegação do histórico de transações (DBP-018)
- [x] Fundamentos da API REST com FastAPI (DBP-019)
- [x] API REST de clientes e validação (DBP-020)
- [x] API REST de contas bancárias e validação (DBP-021)
- [x] Depósitos, saques e consulta de saldo pela API REST (DBP-022)
- [x] API REST de extrato bancário (DBP-023)
- [x] Conexão PostgreSQL e gerenciamento de sessões
- [ ] Integração das operações bancárias com PostgreSQL
- [x] Mapeamentos ORM iniciais com SQLAlchemy e testes unitários
- [x] Relacionamentos ORM e chaves estrangeiras
- [x] Migrações iniciais de banco de dados com Alembic
- [x] Contratos de repositório e repositório de clientes em memória
- [ ] Implementações de repositórios SQLAlchemy e integração à aplicação
- [ ] Testes automatizados de integração com PostgreSQL
- [ ] Autenticação e autorização
- [ ] Clean Architecture
- [ ] Domain-Driven Design (DDD)
- [ ] CQRS
- [ ] Integração com Redis
- [ ] Conteinerização com Docker
- [ ] Pipeline de CI/CD
- [ ] Deploy em nuvem
- [ ] Monitoramento e observabilidade

### Fluxo de Desenvolvimento

O projeto utiliza um fluxo de desenvolvimento baseado em branches:

- `main`: Versões publicadas (incluindo pré-releases)
- `develop`: Integração de desenvolvimento
- `feature/*`: Implementação de funcionalidades
- `release/*`: Preparação e validação final de versões

As atividades de desenvolvimento seguem o fluxo:

```text
Implementação da Funcionalidade
        |
        v
Testes Automatizados
        |
        v
Revisão de Código
        |
        v
Pull Request
        |
        v
Integração na Develop
        |
        v
Preparação e Publicação da Versão
```

### Padrão de Commits

O projeto utiliza o padrão Conventional Commits:

| Prefixo | Finalidade |
|---|---|
| feat | Novas funcionalidades |
| fix | Correção de erros |
| refactor | Refatoração de código |
| test | Testes automatizados |
| docs | Documentação |
| chore | Configurações e manutenção |

### Autora

**Railene Cunha**

Desenvolvedora de Software | Desenvolvimento Backend Python

[Perfil no GitHub](https://github.com/RaileneCunha)
