# simulação de um módulo de cálculos financeiros com validação de dados, 
# tratamento de erros e histórico de operações.

class CalculadoraFinanceira:
    def __init__(self):
        self.historico = []

    def somar(self, a: float, b: float) -> float:
        resultado = a + b
        self.historico.append(f"Soma: {a} + {b} = {resultado}")
        return resultado

    def dividir(self, numerador: float, denominador: float) -> float:
        if denominador == 0:
            raise ValueError("Não é possível dividir por zero.")
        
        resultado = numerador / denominador
        self.historico.append(f"Divisão: {numerador} / {denominador} = {resultado}")
        return resultado

    def calcular_juros_compostos(self, principal: float, taxa: float, periodos: int) -> float:
        """
        Calcula o montante final com juros compostos.
        Fórmula: M = C * (1 + i)^t
        """
        if principal <= 0:
            raise ValueError("O valor principal deve ser maior que zero.")
        if taxa < 0:
            raise ValueError("A taxa de juros não pode ser negativa.")
        if periodos <= 0:
            raise ValueError("O número de períodos deve ser maior que zero.")

        montante = principal * ((1 + taxa) ** periodos)
        resultado_arredondado = round(montante, 2)
        
        self.historico.append(
            f"Juros Compostos: Principal={principal}, Taxa={taxa}, Períodos={periodos} -> Montante={resultado_arredondado}"
        )
        return resultado_arredondado