# 🧮 Calculadora Financeira & Suíte de Testes Automatizados

Módulo de cálculo financeiro desenvolvido em Python, focado em Orientação a Objetos, tratamento de exceções e cobertura completa de testes unitários automatizados com **Pytest** e **CI/CD via GitHub Actions**.

![CI Status](https://github.com/juliane-lr/calculadora-pytest/actions/workflows/test.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat&logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-100%25-0A9EDC?style=flat&logo=pytest&logoColor=white)

---

## Sobre o Projeto

Este projeto foi construído para demonstrar a aplicação prática de **Testes Unitários Automatizados** e **Integração Contínua (CI/CD)** em regras de negócio financeiras. O foco principal é garantir a integridade dos cálculos, validação de limites de entrada e tratamento adequado de erros.

### Funcionalidades
- **Operações Básicas:** Soma, subtração, multiplicação e divisão com validação de divisão por zero.
- **Cálculo de Juros Compostos:** Cálculo financeiro com tratamento de limites para taxa, período e valor principal.
- **Histórico de Operações:** Mapeamento de estado interno para auditoria de cálculos executados.

---

## Práticas de Teste Aplicadas

A suíte de testes em `test_calculadora.py` atinge **100% de Cobertura de Código** (`pytest-cov`) e utiliza as melhores práticas do mercado:
1. **Padrão AAA (Arrange, Act, Assert):** Estrutura limpa e organizada em cada caso de teste.
2. **Fixtures (`@pytest.fixture`):** Reutilização eficiente de instâncias limpas da classe antes de cada teste.
3. **Parametrização (`@pytest.mark.parametrize`):** Validação de múltiplos cenários de dados sem repetição de código.
4. **Testes de Exceção (`pytest.raises`):** Garantia de que as exceções corretas são lançadas diante de dados inválidos.

---

## Tecnologias Utilizadas

- **Python 3.12**
- **Pytest & Pytest-Cov**
- **GitHub Actions (CI/CD Pipeline)**

---

## Estrutura do Repositório

```text
calculadora-pytest/
│
├── .github/workflows/
│   └── test.yml          # Esteira de CI/CD do GitHub Actions
├── calculadora/
│   ├── calculadora.py    # Classe CalculadoraFinanceira (Regras de negócio)
│   └── test_calculadora.py # Suíte de testes automatizados com Pytest
├── .gitignore
└── README.md             # Documentação do projeto


Como Executar o Projeto Localmente
1. Clonar o repositório
Bash
git clone [https://github.com/juliane-lr/calculadora-pytest.git](https://github.com/juliane-lr/calculadora-pytest.git)
cd calculadora-pytest
2. Criar e ativar o ambiente virtual
Bash
# Linux/macOS
python3 -m venv .venv
source .venv/bin/activate

# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
3. Instalar as dependências
Bash
pip install pytest pytest-cov

Executando os Testes e Relatório de Cobertura
Para rodar os testes unitários no terminal:

Bash
cd calculadora
pytest -v

Para verificar o relatório detalhado de cobertura de código (100%):

Bash
pytest --cov=calculadora --cov-report=term-missing

Saída esperada do Pytest:
Plaintext
test_calculadora.py::test_soma_numeros_positivos PASSED                 [ 11%]
test_calculadora.py::test_soma_numeros_negativos PASSED                 [ 22%]
test_calculadora.py::test_divisao_com_sucesso PASSED                    [ 33%]
test_calculadora.py::test_divisao_por_zero_deve_lancar_excecao PASSED   [ 44%]
test_calculadora.py::test_calculo_juros_compostos_sucesso PASSED         [ 55%]
test_calculadora.py::test_juros_compostos_taxa_invalida PASSED          [ 66%]
test_calculadora.py::test_juros_compostos_periodos_invalidos PASSED     [ 77%]
test_calculadora.py::test_juros_compostos_principal_invalido PASSED     [ 88%]
test_calculadora.py::test_historico_registra_operacoes PASSED           [100%]

----------------------------------------------------------------------
TOTAL 100% COVERAGE
============================== 11 passed in 0.08s ==============================
