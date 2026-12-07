import unittest
from datetime import date, timedelta
from estoque import verificar_validade


class TestEstoque(unittest.TestCase):

    def test_produto_vencido(self):
        resultado = verificar_validade(date.today() - timedelta(days=1))
        self.assertEqual(resultado, "Vencido")

    def test_produto_proximo_validade(self):
        resultado = verificar_validade(date.today() + timedelta(days=3))
        self.assertEqual(resultado, "Próximo do vencimento")

    def test_produto_dentro_validade(self):
        resultado = verificar_validade(date.today() + timedelta(days=20))
        self.assertEqual(resultado, "Dentro da validade")


if __name__ == "__main__":
    unittest.main()
