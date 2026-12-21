# Digital Banking Platform

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Pytest](https://img.shields.io/badge/Tests-85%20Passed-brightgreen)
![Coverage](https://img.shields.io/badge/Coverage-71%25-yellow)
![Version](https://img.shields.io/badge/Version-0.3.0--dev-blue)
![Status](https://img.shields.io/badge/Status-In%20development-orange)

[English](#english) | [Português](#português)

---

## English

### Overview

Digital Banking Platform is a Python-based banking application designed to simulate financial operations and demonstrate backend software engineering practices.

The project is developed incrementally, focusing on business logic, modular architecture, data integrity, automated testing, exception handling, code quality, maintainability, and version control.

### Project Status

- Version: 0.3.0-dev
- Status: Published pre-release v0.2.0; v0.3.0 in development
- Current milestone: Transaction Statement REST API (DBP-023)
- Automated tests: 85 passed
- Overall statement coverage: 71%
- BankAccount and TransactionHistory model statement coverage: 100%

Current metrics describe the development branch; published releases retain their historical metrics.

### Release History

| Version | Milestone | Automated tests passed | Statement coverage | Classification |
|---|---|---:|---:|---|
| v0.1.0 | Initial Release | 54 | 51% | Published pre-release |
| v0.2.0 | Object-Oriented Banking | 59 | 57% | Published pre-release |

Key changes in v0.2.0: object-oriented customer and account models, read-only balance, encapsulated transaction history, Decimal monetary calculations, and transaction history composition and delegation.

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

Monetary inputs are parsed directly from strings into `Decimal`. Deposits and withdrawals are normalized to two decimal places using `ROUND_HALF_UP` before balance updates; withdrawals are checked against the available balance after normalization.

Each `BankAccount` creates its own `TransactionHistory` instance and delegates transaction registration and retrieval to it. The `BankAccount.history` property continues to return an independent deep copy. The redundant `get_statement()` helper was removed; the CLI now reads the property directly.

### Technologies and Tools

| Technology | Purpose |
|---|---|
| Python 3.13 | Backend development |
| FastAPI 0.168.1 | REST API framework |
| Uvicorn | ASGI server |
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
- Code coverage analysis
- Code review
- Feature branches
- Pull requests
- Conventional Commits

### Project Structure

```text
digital-banking-platform/
├── app/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   └── schemas.py
│   ├── accounts.py
│   ├── banking.py
│   ├── customers.py
│   ├── main.py
│   ├── validators.py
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
│   ├── test_transaction_history.py
│   └── test_validators.py
├── docs/
│   ├── banking-core-tests.md
│   ├── customer-account-management-tests.md
│   └── automated-testing.md
├── .gitignore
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

Switch to the development branch:

```bash
git switch develop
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

### Running the REST API

```bash
python -m uvicorn app.api.main:app --reload
```

Local server: http://127.0.0.1:8000. Interactive documentation: http://127.0.0.1:8000/docs. OpenAPI schema: `/openapi.json`.

| Method | Endpoint | Expected status | Response |
|---|---|---:|---|
| GET | `/` | 200 | Welcome message and API version `0.3.0-dev` |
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
| **Total** | **87** | **87** |

Manual test pass rate: 100%.

These results represent cumulative manual test scenarios executed throughout the development milestones.

### Automated Testing

The project includes 85 automated tests implemented using Pytest.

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
| **Total** | **85** | **85** | **71%** |

Automated test pass rate: 100%.

Last regression validation: December 20, 2026 (85 passed in 2.00s).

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

### Running Automated Tests

Run the complete test suite:

```bash
python -m pytest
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

Current aggregate coverage and measured module breakdown:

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
| **Total** | **311** | **91** | **71%** |

The command-line interface is not yet covered by automated tests.

Full statement coverage does not guarantee the absence of defects or complete coverage of all possible scenarios.

### Technical Documentation

- [Banking Core Tests](docs/banking-core-tests.md)
- [Customer and Account Management Tests](docs/customer-account-management-tests.md)
- [Automated Testing and Code Coverage](docs/automated-testing.md)

### Current Limitations

- In-memory data storage
- No database persistence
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
- [ ] PostgreSQL integration
- [ ] SQLAlchemy ORM
- [ ] Database migrations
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

- Versão: 0.3.0-dev
- Status: Pré-release v0.2.0 publicada; v0.3.0 em desenvolvimento
- Etapa atual: API REST de extrato bancário (DBP-023)
- Testes automatizados: 85 aprovados
- Cobertura geral de instruções: 71%
- Cobertura de instruções dos modelos BankAccount e TransactionHistory: 100%

As métricas atuais descrevem a branch de desenvolvimento; as releases publicadas mantêm seus indicadores históricos.

### Histórico de Releases

| Versão | Marco | Testes automatizados aprovados | Cobertura de instruções | Classificação |
|---|---|---:|---:|---|
| v0.1.0 | Versão inicial | 54 | 51% | Pré-release publicada |
| v0.2.0 | Arquitetura bancária orientada a objetos | 59 | 57% | Pré-release publicada |

Principais mudanças da v0.2.0: modelos de clientes e contas orientados a objetos, saldo somente para leitura, histórico encapsulado, cálculos monetários com Decimal e composição e delegação do histórico de transações.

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

As entradas monetárias são convertidas diretamente de strings para `Decimal`. Depósitos e saques são normalizados para duas casas decimais com `ROUND_HALF_UP` antes da atualização do saldo; os saques são comparados ao saldo disponível após a normalização.

Cada `BankAccount` cria sua própria instância de `TransactionHistory` e delega a ela o registro e a consulta de transações. A propriedade `BankAccount.history` continua retornando uma cópia profunda independente. A função redundante `get_statement()` foi removida; a CLI agora acessa diretamente a propriedade.

### Tecnologias e Ferramentas

| Tecnologia | Finalidade |
|---|---|
| Python 3.13 | Desenvolvimento backend |
| FastAPI 0.168.1 | Framework de API REST |
| Uvicorn | Servidor ASGI |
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
- Análise de cobertura de código
- Revisão de código
- Branches de funcionalidades
- Pull Requests
- Conventional Commits

### Estrutura do Projeto

```text
digital-banking-platform/
├── app/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   └── schemas.py
│   ├── accounts.py
│   ├── banking.py
│   ├── customers.py
│   ├── main.py
│   ├── validators.py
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
│   ├── test_transaction_history.py
│   └── test_validators.py
├── docs/
│   ├── banking-core-tests.md
│   ├── customer-account-management-tests.md
│   └── automated-testing.md
├── .gitignore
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

Acesse a branch de desenvolvimento:

```bash
git switch develop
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

### Executando a API REST

```bash
python -m uvicorn app.api.main:app --reload
```

Servidor local: http://127.0.0.1:8000. Documentação interativa: http://127.0.0.1:8000/docs. Esquema OpenAPI: `/openapi.json`.

| Método | Endpoint | Status esperado | Resposta |
|---|---|---:|---|
| GET | `/` | 200 | Mensagem de boas-vindas e versão da API `0.3.0-dev` |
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
| **Total** | **87** | **87** |

Taxa de aprovação dos testes manuais: 100%.

Os resultados representam o total acumulado de cenários manuais executados durante as etapas de desenvolvimento.

### Testes Automatizados

O projeto possui 85 testes automatizados implementados utilizando Pytest.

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
| **Total** | **85** | **85** | **71%** |

Taxa de aprovação dos testes automatizados: 100%.

Última validação de regressão: 20/12/2026 (85 testes aprovados em 2,00 s).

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

### Executando os Testes Automatizados

Execute toda a suíte de testes:

```bash
python -m pytest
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

Cobertura consolidada atual e distribuição medida por módulo:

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
| **Total** | **311** | **91** | **71%** |

A interface de linha de comando ainda não possui cobertura de testes automatizados.

A cobertura integral das instruções não garante a ausência de defeitos nem a validação de todos os cenários possíveis.

### Documentação Técnica

- [Testes das operações bancárias](docs/banking-core-tests.md)
- [Testes de gerenciamento de clientes e contas](docs/customer-account-management-tests.md)
- [Testes automatizados e cobertura de código](docs/automated-testing.md)

### Limitações Atuais

- Armazenamento de dados em memória
- Ausência de persistência em banco de dados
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
- [ ] Integração com PostgreSQL
- [ ] ORM com SQLAlchemy
- [ ] Migrações de banco de dados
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