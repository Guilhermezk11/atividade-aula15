import unittest
from desconto import calcular_total


# fazer os testes 
class TestCalcularTotal(unittest.TestCase):
    #teste de borda 99.99 sem desconto
    def test_borda_99_99_sem_desconto(self):
        self.assertAlmostEqual(calcular_total(99.99), 99.99)
    #teste de borda 100 tem 10%
    def test_borda_100_tem_10_por_cento(self):
        self.assertAlmostEqual(calcular_total(100), 90)
    #teste de borda 499.99 tem 10%
    def test_borda_499_99_tem_10_por_cento(self):
        self.assertAlmostEqual(calcular_total(499.99), 449.99)
    #teste de borda 5000 tem 20%
    def test_borda_500_tem_20_por_cento(self):
        self.assertAlmostEqual(calcular_total(500), 400)
    #teste negativo 
    def test_negativo_gera_excecao(self):
        with self.assertRaises(ValueError):
            calcular_total(-1)


if __name__ == "__main__":
    unittest.main()