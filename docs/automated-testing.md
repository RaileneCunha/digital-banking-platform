# Automated Testing — Digital Banking Platform

## English

### Overview

The automated test suite validates banking operations, customer management, account management, financial input validation, and exception handling.

**Test date:** December 5, 2026  
**Status:** All planned tests passed.

### Testing Tools

- Python 3.13.14
- Pytest 9.2.0
- Pytest-cov 7.1.0
- Coverage 7.18.0

### Test Results

| Module | Tests | Status | Coverage |
|---|---:|---|---:|
| Banking | 33 | Passed | 100% |
| Customers | 6 | Passed | 100% |
| Accounts | 7 | Passed | 100% |
| Validators | 8 | Passed | 100% |
| Main | 0 | Not tested | 0% |
| **Total** | **54** | **Passed** | **51%** |

### Testing Techniques

- Unit testing
- Assertions
- Test parametrization
- Fixtures
- Monkeypatch
- Exception handling validation
- Statement coverage analysis

### Installation and Execution

Install development dependencies:

`python -m pip install -r requirements-dev.txt`

Run all automated tests:

`python -m pytest`

Generate a coverage report:

`python -m pytest --cov=app --cov-report=term-missing`

### Current Limitations

The command-line interface is not yet covered by automated tests. Financial operations still use floating-point arithmetic, and additional business-layer validation is required.

Full statement coverage does not guarantee that every possible scenario has been tested.

---

## Português

### Visão Geral

A suíte de testes automatizados valida operações bancárias, gerenciamento de clientes, gerenciamento de contas, validação de entradas financeiras e tratamento de exceções.

**Data dos testes:** 05/12/2026  
**Status:** Todos os testes planejados foram aprovados.

### Ferramentas de Teste

- Python 3.13.14
- Pytest 9.2.0
- Pytest-cov 7.1.0
- Coverage 7.18.0

### Resultados dos Testes

| Módulo | Testes | Status | Cobertura |
|---|---:|---|---:|
| Banking | 33 | Aprovado | 100% |
| Customers | 6 | Aprovado | 100% |
| Accounts | 7 | Aprovado | 100% |
| Validators | 8 | Aprovado | 100% |
| Main | 0 | Não testado | 0% |
| **Total** | **54** | **Aprovado** | **51%** |

### Técnicas de Teste

- Testes unitários
- Asserções
- Parametrização de testes
- Fixtures
- Monkeypatch
- Validação do tratamento de exceções
- Análise de cobertura de instruções

### Instalação e Execução

Instalar as dependências de desenvolvimento