# Digital Banking Platform

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Pytest](https://img.shields.io/badge/Tests-51%20Passed-brightgreen)
![Coverage](https://img.shields.io/badge/Coverage-52%25-yellow)
![Version](https://img.shields.io/badge/Version-0.1.0-blue)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

[English](#english) | [Português](#português)

---

## English

### Overview

Digital Banking Platform is a Python-based banking application designed to simulate financial operations and demonstrate backend software engineering practices.

The project is developed incrementally, focusing on business logic, modular architecture, data integrity, automated testing, exception handling, code quality, maintainability, and version control.

### Project Status

- Version: 0.1.0
- Status: In development (initial pre-release v0.1.0 published)
- Current milestone: Transaction History Encapsulation (DBP-016)
- Automated tests: 51 passed
- Overall statement coverage: 52%
- Statement coverage of tested business and validation modules: 100%

The metrics below describe the current development revision, not the published v0.1.0 tag (54 tests, 51% statement coverage).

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
- Independent account balances
- Independent transaction histories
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

The `BankAccount.history` property returns an independent deep copy. The redundant `get_statement()` helper was removed; the CLI now reads the property directly.

### Technologies and Tools

| Technology | Purpose |
|---|---|
| Python 3.13 | Backend development |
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
- Modular architecture
- Separation of responsibilities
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
│   ├── accounts.py
│   ├── banking.py
│   ├── customers.py
│   ├── main.py
│   ├── validators.py
│   └── models/
│       ├── __init__.py
│       ├── bank_account.py
│       └── customer.py
├── tests/
│   ├── test_accounts.py
│   ├── test_bank_account_model.py
│   ├── test_banking.py
│   ├── test_customer_model.py
│   ├── test_customers.py
│   └── test_validators.py
├── docs/
│   ├── banking-core-tests.md
│   ├── customer-account-management-tests.md
│   └── automated-testing.md
├── .gitignore
├── pytest.ini
├── requirements-dev.txt
└── README.md
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| customers.py | Customer registration, lookup and validation |
| accounts.py | Bank account creation, lookup and validation |
| banking.py | Deposit and withdrawal totals |
| models/bank_account.py | Bank account model, encapsulated balance and transaction history, deposits and withdrawals |
| models/customer.py | Customer model and email updates |
| validators.py | Financial input validation and exception handling |
| main.py | Command-line interface and application execution |
| tests/ | Automated test suite |
| docs/ | Technical and testing documentation |
| pytest.ini | Pytest configuration |
| requirements-dev.txt | Development dependencies |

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

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run the application:

```bash
python -m app.main
```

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
| **Total** | **58** | **58** |

Manual test pass rate: 100%.

These results represent cumulative manual test scenarios executed throughout the development milestones.

### Automated Testing

The project includes 51 automated tests implemented using Pytest.

| Module | Tests | Passed | Statement Coverage |
|---|---:|---:|---:|
| Banking | 2 | 2 | 100% |
| BankAccount model | 26 | 26 | 100% |
| Customer model | 2 | 2 | 100% |
| Customers | 6 | 6 | 100% |
| Accounts | 7 | 7 | 100% |
| Validators | 8 | 8 | 100% |
| Main | 0 | 0 | 0% |
| **Total** | **51** | **51** | **52%** |

Automated test pass rate: 100%.

Last validation: December 10, 2026.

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
- Statement coverage measurement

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

Current coverage results:

| Module | Statements | Missing | Coverage |
|---|---:|---:|---:|
| accounts.py | 21 | 0 | 100% |
| banking.py | 12 | 0 | 100% |
| customers.py | 16 | 0 | 100% |
| models/bank_account.py | 30 | 0 | 100% |
| models/customer.py | 7 | 0 | 100% |
| validators.py | 12 | 0 | 100% |
| main.py | 91 | 91 | 0% |
| **Total** | **189** | **91** | **52%** |

The business and validation modules achieved 100% statement coverage.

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
- Floating-point representation of monetary values
- Additional business-layer financial validation required
- No automated command-line interface testing
- No REST API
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
- [ ] First stable release
- [x] Object-oriented programming
- [x] Bank account balance encapsulation
- [x] Object-oriented banking integration
- [x] Transaction history encapsulation and defensive copying
- [ ] Decimal-based monetary calculations
- [ ] REST API with FastAPI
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

- `main`: Stable releases
- `develop`: Development integration
- `feature/*`: Feature implementation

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
Stable Release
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

- Versão: 0.1.0
- Status: Em desenvolvimento (pré-release inicial v0.1.0 publicada)
- Etapa atual: Encapsulamento do histórico de transações (DBP-016)
- Testes automatizados: 51 aprovados
- Cobertura geral de instruções: 52%
- Cobertura de instruções dos módulos de negócio e validação testados: 100%

As métricas abaixo descrevem a revisão atual de desenvolvimento, não a tag publicada v0.1.0 (54 testes, 51% de cobertura de instruções).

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
- Saldos independentes por conta
- Históricos de transações independentes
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

A propriedade `BankAccount.history` retorna uma cópia profunda independente. A função redundante `get_statement()` foi removida; a CLI agora acessa diretamente a propriedade.

### Tecnologias e Ferramentas

| Tecnologia | Finalidade |
|---|---|
| Python 3.13 | Desenvolvimento backend |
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
- Arquitetura modular
- Separação de responsabilidades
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
│   ├── accounts.py
│   ├── banking.py
│   ├── customers.py
│   ├── main.py
│   ├── validators.py
│   └── models/
│       ├── __init__.py
│       ├── bank_account.py
│       └── customer.py
├── tests/
│   ├── test_accounts.py
│   ├── test_bank_account_model.py
│   ├── test_banking.py
│   ├── test_customer_model.py
│   ├── test_customers.py
│   └── test_validators.py
├── docs/
│   ├── banking-core-tests.md
│   ├── customer-account-management-tests.md
│   └── automated-testing.md
├── .gitignore
├── pytest.ini
├── requirements-dev.txt
└── README.md
```

### Responsabilidades dos Módulos

| Módulo | Responsabilidade |
|---|---|
| customers.py | Cadastro, busca e validação de clientes |
| accounts.py | Criação, busca e validação de contas bancárias |
| banking.py | Totalização de depósitos e saques |
| models/bank_account.py | Modelo de conta, saldo e histórico encapsulados, depósitos e saques |
| models/customer.py | Modelo de cliente e atualização de e-mail |
| validators.py | Validação de entradas financeiras e tratamento de exceções |
| main.py | Interface de linha de comando e execução da aplicação |
| tests/ | Suíte de testes automatizados |
| docs/ | Documentação técnica e de testes |
| pytest.ini | Configuração do Pytest |
| requirements-dev.txt | Dependências de desenvolvimento |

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

Instale as dependências de desenvolvimento:

```bash
python -m pip install -r requirements-dev.txt
```

Execute a aplicação:

```bash
python -m app.main
```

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
| **Total** | **58** | **58** |

Taxa de aprovação dos testes manuais: 100%.

Os resultados representam o total acumulado de cenários manuais executados durante as etapas de desenvolvimento.

### Testes Automatizados

O projeto possui 51 testes automatizados implementados utilizando Pytest.

| Módulo | Testes | Aprovados | Cobertura de instruções |
|---|---:|---:|---:|
| Banking | 2 | 2 | 100% |
| Modelo BankAccount | 26 | 26 | 100% |
| Modelo Customer | 2 | 2 | 100% |
| Customers | 6 | 6 | 100% |
| Accounts | 7 | 7 | 100% |
| Validators | 8 | 8 | 100% |
| Main | 0 | 0 | 0% |
| **Total** | **51** | **51** | **52%** |

Taxa de aprovação dos testes automatizados: 100%.

Última validação: 10/12/2026.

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
- Medição da cobertura de instruções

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

Resultados atuais de cobertura:

| Módulo | Instruções | Não cobertas | Cobertura |
|---|---:|---:|---:|
| accounts.py | 21 | 0 | 100% |
| banking.py | 12 | 0 | 100% |
| customers.py | 16 | 0 | 100% |
| models/bank_account.py | 30 | 0 | 100% |
| models/customer.py | 7 | 0 | 100% |
| validators.py | 12 | 0 | 100% |
| main.py | 91 | 91 | 0% |
| **Total** | **189** | **91** | **52%** |

Os módulos de negócio e validação atingiram 100% de cobertura de instruções.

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
- Representação de valores monetários utilizando ponto flutuante
- Necessidade de validações financeiras adicionais na camada de negócio
- Ausência de testes automatizados da interface CLI
- Ausência de API REST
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
- [ ] Primeira versão estável
- [x] Programação orientada a objetos
- [x] Encapsulamento do saldo bancário
- [x] Integração bancária orientada a objetos
- [x] Encapsulamento do histórico de transações e cópias defensivas
- [ ] Cálculos monetários utilizando Decimal
- [ ] API REST com FastAPI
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

- `main`: Versões estáveis
- `develop`: Integração de desenvolvimento
- `feature/*`: Implementação de funcionalidades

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
Publicação da Versão Estável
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