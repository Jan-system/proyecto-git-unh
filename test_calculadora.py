import unittest
from calculadora import sumar, restar, multiplicar, dividir


class PruebasCalculadora(unittest.TestCase):
    def test_sumar(self):
        self.assertEqual(sumar(4, 6), 10)

    def test_restar(self):
        self.assertEqual(restar(10, 3), 7)

    def test_multiplicar(self):
        self.assertEqual(multiplicar(3, 5), 15)

    def test_dividir(self):
        self.assertEqual(dividir(20, 4), 5)

    def test_dividir_por_cero(self):
        with self.assertRaises(ValueError):
            dividir(10, 0)


if __name__ == "__main__":
    unittest.main()
