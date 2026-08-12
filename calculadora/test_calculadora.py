import pytest
from calculadora import CalculadoraFinanceira

# Fixture: cria uma nova instância limpa da calculadora antes de cada teste
@pytest.fixture
def calc():
    return CalculadoraFinanceira()


# --- TESTES DE SOMA ---

def test_soma_numeros_positivos(calc):
    assert calc.somar(10, 5) == 15

def test_soma_numeros_negativos(calc):
    assert calc.somar(-5, -5) == -10


# --- TESTES DE DIVISÃO ---

def test_divisao_com_sucesso(calc):
    assert calc.dividir(10, 2) == 5.0

def test_divisao_por_zero_deve_lancar_excecao(calc):
    with pytest.raises(ValueError, match="Não é possível dividir por zero."):
        calc.dividir(10, 0)


# --- TESTES DE JUROS COMPOSTOS (COM PARAMETRIZAÇÃO) ---

# Roda o mesmo teste 3 vezes com entradas e resultados esperados diferentes
@pytest.mark.parametrize(
    "principal, taxa, periodos, esperado",
    [
        (1000.0, 0.05, 12, 1795.86),  # 1000 a 5% a.m. por 12 meses
        (500.0, 0.10, 2, 605.0),       # 500 a 10% por 2 períodos
        (100.0, 0.0, 5, 100.0),        # Taxa zero
    ]
)
def test_calculo_juros_compostos_sucesso(calc, principal, taxa, periodos, esperado):
    resultado = calc.calcular_juros_compostos(principal, taxa, periodos)
    assert resultado == esperado


def test_juros_compostos_principal_invalido(calc):
    with pytest.raises(ValueError, match="O valor principal deve ser maior que zero."):
        calc.calcular_juros_compostos(0, 0.05, 12)

def test_juros_compostos_taxa_invalida(calc):
    with pytest.raises(ValueError, match="A taxa de juros não pode ser negativa."):
        calc.calcular_juros_compostos(100, -0.05, 12)

def test_juros_compostos_periodos_invalidos(calc):
    with pytest.raises(ValueError, match="O número de períodos deve ser maior que zero."):
        calc.calcular_juros_compostos(100, 0.05, 0)


# --- TESTE DE HISTÓRICO (ESTADO DA APLICAÇÃO) ---

def test_historico_registra_operacoes(calc):
    calc.somar(5, 5)
    calc.dividir(20, 4)
    
    assert len(calc.historico) == 2
    assert calc.historico[0] == "Soma: 5 + 5 = 10"
    assert calc.historico[1] == "Divisão: 20 / 4 = 5.0"