# Digital Banking Platform

[English](#english) | [Português](#português)

---

## English

### Overview

Digital Banking Platform is a Python-based banking application designed to simulate financial operations and demonstrate backend software engineering practices.

The project is developed incrementally, focusing on business logic, modular architecture, data integrity, testing, code quality, and version control.

### Project Status

- Version: 0.1.0-dev
- Status: In Development
- Current milestone: Customer and Account Management

### Features

- Customer registration and management
- Multiple bank accounts per customer
- Customer and account lookup
- Duplicate identifier prevention
- Customer existence validation
- Deposit validation and processing
- Withdrawal validation and processing
- Independent account balances
- Independent transaction histories
- Available balance consultation
- Bank statement generation
- Financial transaction registration
- Total deposits and withdrawals calculation
- Command-line interface (CLI)
- Business rule validation

### Technologies

- Python 3
- Git
- GitHub
- Visual Studio Code

### Project Structure

```text
digital-banking-platform/
├── app/
│   ├── __init__.py
│   ├── accounts.py
│   ├── banking.py
│   ├── customers.py
│   └── main.py
├── docs/
│   ├── banking-core-tests.md
│   └── customer-account-management-tests.md
├── .gitignore
└── README.md
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| customers.py | Customer registration, lookup and validation |
| accounts.py | Bank account creation, lookup and validation |
| banking.py | Financial operations and transaction management |
| main.py | Command-line interface and application execution |

### Getting Started

Clone the repository:

```bash
git clone https://github.com/RaileneCunha/digital-banking-platform.git
```

Navigate to the project directory:

```bash
cd digital-banking-platform
```

Switch to the current feature branch:

```bash
git switch feature/customer-account-management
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

### Testing

The application has undergone manual integration testing to validate financial operations, customer management, account management and business rules.

| Test suite | Scenarios | Passed |
|---|---:|---:|
| Banking Core | 11 | 11 |
| Customer and Account Management | 18 | 18 |
| Total | 29 | 29 |

Manual test pass rate: 100%.

Test documentation:

- [Banking Core Tests](docs/banking-core-tests.md)
- [Customer and Account Management Tests](docs/customer-account-management-tests.md)

Automated testing and code coverage measurement will be introduced in future iterations.

### Current Limitations

- In-memory data storage
- No database persistence
- No authentication or authorization
- Floating-point representation of monetary values
- Limited input error handling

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
- [ ] Exception handling
- [ ] Object-oriented programming
- [ ] Decimal-based monetary calculations
- [ ] Automated testing
- [ ] REST API with FastAPI
- [ ] PostgreSQL integration
- [ ] Authentication and authorization
- [ ] Docker containerization
- [ ] CI/CD pipeline
- [ ] Cloud deployment

### Development Workflow

The project follows a branch-based development workflow:

- `main`: Stable releases
- `develop`: Development integration
- `feature/*`: Feature implementation

### Author

**Railene Cunha**

Software Developer | Python Backend Development

---

## Português

### Visão Geral

Digital Banking Platform é uma aplicação bancária desenvolvida em Python, com o objetivo de simular operações financeiras e demonstrar práticas de engenharia de software backend.

O projeto é desenvolvido de forma incremental, com foco em regras de negócio, arquitetura modular, integridade dos dados, testes, qualidade de código e controle de versão.

### Status do Projeto

- Versão: 0.1.0-dev
- Status: Em desenvolvimento
- Etapa atual: Gerenciamento de clientes e contas bancárias

### Funcionalidades

- Cadastro e gerenciamento de clientes
- Múltiplas contas bancárias por cliente
- Busca de clientes e contas
- Prevenção de identificadores duplicados
- Validação da existência de clientes
- Validação e processamento de depósitos
- Validação e processamento de saques
- Saldos independentes por conta
- Históricos de transações independentes
- Consulta de saldo disponível
- Geração de extrato bancário
- Registro de transações financeiras
- Totalização de depósitos e saques
- Interface de linha de comando (CLI)
- Validação das regras de negócio

### Tecnologias

- Python 3
- Git
- GitHub
- Visual Studio Code

### Estrutura do Projeto

```text
digital-banking-platform/
├── app/
│   ├── __init__.py
│   ├── accounts.py
│   ├── banking.py
│   ├── customers.py
│   └── main.py
├── docs/
│   ├── banking-core-tests.md
│   └── customer-account-management-tests.md
├── .gitignore
└── README.md
```

### Responsabilidades dos Módulos

| Módulo | Responsabilidade |
|---|---|
| customers.py | Cadastro, busca e validação de clientes |
| accounts.py | Criação, busca e validação de contas bancárias |
| banking.py | Operações financeiras e gerenciamento de transações |
| main.py | Interface de linha de comando e execução da aplicação |

### Como Executar

Clone o repositório:

```bash
git clone https://github.com/RaileneCunha/digital-banking-platform.git
```

Acesse o diretório do projeto:

```bash
cd digital-banking-platform
```

Acesse a branch atual da funcionalidade:

```bash
git switch feature/customer-account-management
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

### Testes

A aplicação passou por testes manuais de integração para validar operações financeiras, gerenciamento de clientes, gerenciamento de contas e regras de negócio.

| Conjunto de testes | Cenários | Aprovados |
|---|---:|---:|
| Operações bancárias fundamentais | 11 | 11 |
| Gerenciamento de clientes e contas | 18 | 18 |
| Total | 29 | 29 |

Taxa de aprovação dos testes manuais: 100%.

Documentação dos testes:

- [Testes das operações bancárias](docs/banking-core-tests.md)
- [Testes de gerenciamento de clientes e contas](docs/customer-account-management-tests.md)

Os testes automatizados e a medição da cobertura de código serão implementados nas próximas etapas.

### Limitações Atuais

- Armazenamento de dados em memória
- Ausência de persistência em banco de dados
- Ausência de autenticação e autorização
- Representação de valores monetários utilizando ponto flutuante
- Tratamento limitado de erros de entrada de dados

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
- [ ] Tratamento de exceções
- [ ] Programação orientada a objetos
- [ ] Cálculos monetários utilizando Decimal
- [ ] Testes automatizados
- [ ] API REST com FastAPI
- [ ] Integração com PostgreSQL
- [ ] Autenticação e autorização
- [ ] Conteinerização com Docker
- [ ] Pipeline de CI/CD
- [ ] Deploy em nuvem

### Fluxo de Desenvolvimento

O projeto utiliza um fluxo de desenvolvimento baseado em branches:

- `main`: Versões estáveis
- `develop`: Integração de desenvolvimento
- `feature/*`: Implementação de funcionalidades

### Autora

**Railene Cunha**

Desenvolvedora de Software | Desenvolvimento Backend Python