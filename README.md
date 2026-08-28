# 🧮 Calculadora Financeira com Testes Automatizados

Projeto em Python desenvolvido para praticar Programação Orientada a Objetos, validação de regras de negócio e testes unitários automatizados com Pytest.

A aplicação implementa operações matemáticas e cálculos financeiros, com tratamento de entradas inválidas, histórico de operações e execução automática da suíte de testes por meio do GitHub Actions.

## 🎯 Objetivo

O projeto foi desenvolvido com foco na aplicação prática de conceitos de qualidade de software e testes automatizados.

Além da implementação das funcionalidades, o trabalho explora diferentes estratégias de teste para validar comportamentos esperados, cenários de erro e regras de negócio.

## ⚙️ Funcionalidades

- Soma de valores;
- Divisão com tratamento de divisão por zero;
- Cálculo de juros compostos com arredondamento monetário;
- Validação de valor principal, taxa e período;
- Registro do histórico das operações realizadas.

## 🧪 Testes automatizados

A suíte de testes foi desenvolvida com **Pytest** e contempla cenários de sucesso, validações e exceções.

Entre as práticas utilizadas estão:

- **Padrão AAA (Arrange, Act, Assert):** organização dos testes em preparação, execução e verificação;
- **Fixtures (`@pytest.fixture`):** criação e reutilização de objetos de teste;
- **Parametrização (`@pytest.mark.parametrize`):** execução de diferentes cenários de entrada sem duplicação desnecessária de código;
- **Testes de exceção (`pytest.raises`):** validação do comportamento da aplicação diante de entradas inválidas;
- **Cobertura de código com `pytest-cov`:** acompanhamento das partes do código exercitadas pela suíte de testes.

Na versão atual, a suíte executa **11 casos de teste** e alcança **100% de cobertura de código**.

## 🔄 Integração contínua

O projeto utiliza **GitHub Actions** para execução automática dos testes.

O workflow é acionado em **pushes e pull requests direcionados às branches `main` ou `master`**, preparando um ambiente com Python 3.12, instalando as dependências e executando a suíte de testes com relatório de cobertura.

Dessa forma, alterações no código podem ser verificadas automaticamente, auxiliando na identificação de falhas e regressões.

## 🛠️ Tecnologias

- Python 3.12
- Pytest
- Pytest-Cov
- Git
- GitHub
- GitHub Actions

## 📁 Estrutura do projeto

```text
calculadora-pytest/
│
├── .github/
│   └── workflows/
│       └── test.yml
│
├── calculadora/
│   ├── calculadora.py
│   └── test_calculadora.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 🚀 Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/juliane-lr/calculadora-pytest.git
cd calculadora-pytest
```

### 2. Crie e ative um ambiente virtual

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Execute os testes

```bash
cd calculadora
pytest -v
```

### 5. Execute os testes com cobertura

```bash
pytest --cov=calculadora --cov-report=term-missing
```

## 📊 Resultados

Na versão atual do projeto:

- **11 casos de teste executados com sucesso**;
- **100% de cobertura de código**;
- validação de cenários de sucesso e de erro;
- execução automatizada da suíte por meio do **GitHub Actions**.

## 📸 Demonstração

Execução automatizada da suíte de testes no GitHub Actions, com **11 casos de teste aprovados e 100% de cobertura de código**.

![Execução dos testes automatizados com Pytest no GitHub Actions](docs/testes-github-actions.png)

## 💡 Aprendizados

O desenvolvimento deste projeto permitiu praticar conceitos relacionados à qualidade de software, incluindo criação e organização de casos de teste, validação de regras de negócio, tratamento de exceções, parametrização de cenários e análise de cobertura.

O projeto também contribuiu para aprofundar conhecimentos em **Python orientado a objetos** e introduzir, na prática, um fluxo de **integração contínua** com execução automatizada de testes.

## 📌 Contexto

Projeto desenvolvido como estudo prático durante minha formação em **Análise e Desenvolvimento de Sistemas**, com foco no aprendizado e aplicação de testes automatizados e qualidade de software.
