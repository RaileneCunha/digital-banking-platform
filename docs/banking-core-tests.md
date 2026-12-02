
# Banking Core — Test Report

[English](#english) | [Português](#português)

---

## English

### Test Information

- Project: Digital Banking Platform
- Version: 0.1.0-dev
- Date: 2026-12-02
- Branch: feature/banking-core
- Tester: Railene Cunha
- Test type: Manual integration testing
- Environment: Local development

### Objective

Validate the integration between core banking operations,
financial transaction history, and the command-line interface.

### Test Scenarios

| ID | Scenario | Expected Result | Status |
|---|---|---|---|
| TC-001 | Initial balance | R$ 2500.00 | PASS |
| TC-002 | Deposit R$ 500 | Balance: R$ 3000.00 | PASS |
| TC-003 | Withdraw R$ 200 | Balance: R$ 2800.00 | PASS |
| TC-004 | Deposit R$ 350 | Balance: R$ 3150.00 | PASS |
| TC-005 | Withdraw R$ 5000 | Transaction rejected | PASS |
| TC-006 | Deposit R$ -100 | Transaction rejected | PASS |
| TC-007 | Withdraw R$ 150 | Balance: R$ 3000.00 | PASS |
| TC-008 | Check balance | R$ 3000.00 | PASS |
| TC-009 | Bank statement | 4 transactions, deposits: R$ 850.00, withdrawals: R$ 350.00 | PASS |
| TC-010 | Invalid menu option | Error message displayed | PASS |
| TC-011 | Exit application | Application terminated | PASS |

### Test Summary

- Total test cases: 11
- Passed: 11
- Failed: 0
- Success rate: 100%

### Conclusion

All planned manual integration tests passed according to
the reported test execution.

Automated tests and additional edge cases will be
implemented in future iterations.

---

## Português

### Informações dos Testes

- Projeto: Digital Banking Platform
- Versão: 0.1.0-dev
- Data: 02/12/2026
- Branch: feature/banking-core
- Responsável pelos testes: Railene Cunha
- Tipo de teste: Teste manual de integração
- Ambiente: Desenvolvimento local

### Objetivo

Validar a integração entre as operações bancárias,
o histórico de transações financeiras e a interface
de linha de comando.

### Cenários de Teste

| ID | Cenário | Resultado Esperado | Status |
|---|---|---|---|
| TC-001 | Saldo inicial | R$ 2500,00 | APROVADO |
| TC-002 | Depósito de R$ 500 | Saldo: R$ 3000,00 | APROVADO |
| TC-003 | Saque de R$ 200 | Saldo: R$ 2800,00 | APROVADO |
| TC-004 | Depósito de R$ 350 | Saldo: R$ 3150,00 | APROVADO |
| TC-005 | Saque de R$ 5000 | Transação rejeitada | APROVADO |
| TC-006 | Depósito de R$ -100 | Transação rejeitada | APROVADO |
| TC-007 | Saque de R$ 150 | Saldo: R$ 3000,00 | APROVADO |
| TC-008 | Consulta de saldo | R$ 3000,00 | APROVADO |
| TC-009 | Extrato bancário | 4 transações, depósitos: R$ 850,00, saques: R$ 350,00 | APROVADO |
| TC-010 | Opção inválida no menu | Mensagem de erro exibida | APROVADO |
| TC-011 | Encerramento da aplicação | Aplicação encerrada | APROVADO |

### Resumo dos Testes

- Total de cenários: 11
- Aprovados: 11
- Reprovados: 0
- Taxa de sucesso: 100%

### Conclusão

Todos os testes manuais de integração planejados foram
aprovados conforme a execução reportada.

Testes automatizados e cenários adicionais de exceção
serão implementados nas próximas etapas.
