
# Digital Banking Platform

[English](#english) | [Português](#português)

---

## English

### Overview

Digital Banking Platform is a Python-based banking application designed to simulate core financial operations and demonstrate backend software development practices.

The project is being developed incrementally, focusing on business logic, modular architecture, testing, code quality, and version control.

### Project Status

- Version: 0.1.0-dev
- Status: In Development

### Features

- Deposit validation and processing
- Withdrawal validation and processing
- Available balance consultation
- Financial transaction registration
- Bank statement generation
- Total deposits calculation
- Total withdrawals calculation
- Command-line interface (CLI)
- Invalid transaction handling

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
│   ├── banking.py
│   └── main.py
├── .gitignore
└── README.md
```

### Getting Started

Clone the repository:

```bash
git clone https://github.com/RaileneCunha/digital-banking-platform.git
```

Navigate to the project directory:

```bash
cd digital-banking-platform
```

Switch to the current development branch:

```bash
git switch feature/banking-core
```

Run the application:

```bash
python -m app.main
```

### Testing

Core banking operations and CLI integration have been manually tested.

Automated testing will be introduced in future iterations.

### Current Limitations

- Single bank account
- In-memory data storage
- No database persistence
- No authentication or authorization
- Floating-point representation of monetary values
- Limited input error handling

### Roadmap

- [x] Core banking operations
- [x] Financial transaction history
- [x] Command-line interface
- [ ] Multiple customers and bank accounts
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

Digital Banking Platform é uma aplicação bancária desenvolvida em Python, com o objetivo de simular operações financeiras e demonstrar práticas de desenvolvimento de software backend.

O projeto está sendo desenvolvido de forma incremental, com foco em regras de negócio, arquitetura modular, testes, qualidade de código e controle de versão.

### Status do Projeto

- Versão: 0.1.0-dev
- Status: Em desenvolvimento

### Funcionalidades

- Validação e processamento de depósitos
- Validação e processamento de saques
- Consulta de saldo disponível
- Registro de transações financeiras
- Geração de extrato bancário
- Totalização de depósitos
- Totalização de saques
- Interface de linha de comando (CLI)
- Tratamento de transações inválidas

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
│   ├── banking.py
│   └── main.py
├── .gitignore
└── README.md
```

### Como Executar

Clone o repositório:

```bash
git clone https://github.com/RaileneCunha/digital-banking-platform.git
```

Acesse o diretório do projeto:

```bash
cd digital-banking-platform
```

Acesse a branch atual de desenvolvimento:

```bash
git switch feature/banking-core
```

Execute a aplicação:

```bash
python -m app.main
```

### Testes

As operações bancárias e a integração com a interface de linha de comando foram testadas manualmente.

Os testes automatizados serão implementados nas próximas etapas do projeto.

### Limitações Atuais

- Gerenciamento de uma única conta bancária
- Armazenamento de dados em memória
- Ausência de persistência em banco de dados
- Ausência de autenticação e autorização
- Representação de valores monetários utilizando ponto flutuante
- Tratamento limitado de erros de entrada de dados

### Roadmap

- [x] Operações bancárias fundamentais
- [x] Histórico de transações financeiras
- [x] Interface de linha de comando
- [ ] Gerenciamento de múltiplos clientes e contas bancárias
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
