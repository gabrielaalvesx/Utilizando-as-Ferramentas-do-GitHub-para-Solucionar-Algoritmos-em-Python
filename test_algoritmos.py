import unittest
from unittest.mock import patch
import algoritmos as alg
from main import executar


class TestAlgoritmos(unittest.TestCase):
    def test_concatenar(self):
        self.assertEqual(alg.concatenar("Olá, ", "DIO"), "Olá, DIO")

    def test_repetir(self):
        self.assertEqual(alg.repetir("Oi", 2), "OiOi")
        self.assertEqual(alg.repetir("Oi", 0), "")

    def test_repeticao_invalida(self):
        for n in (-1, 5001):
            self.assertRaises(ValueError, alg.repetir, "Oi", n)

    def test_operacoes(self):
        for op, esperado in zip("+-*/", [7, 3, 10, 2.5]):
            with self.subTest(op=op):
                self.assertEqual(alg.calcular(5, op, 2), esperado)

    def test_divisao_por_zero(self):
        self.assertRaises(ValueError, alg.calcular, 5, "/", 0)

    def test_operador_invalido(self):
        self.assertRaises(ValueError, alg.calcular, 1, "?", 2)

    def test_paridade(self):
        self.assertEqual(alg.paridade(0), "par")
        self.assertEqual(alg.paridade(-3), "ímpar")

    def test_media(self):
        self.assertAlmostEqual(alg.media(0, 8, 10), 6)

    def test_nota_invalida(self):
        self.assertRaises(ValueError, alg.media, 8, 11, 9)

    def test_frases(self):
        self.assertTrue(alg.palindromo("A grama é amarga!"))
        self.assertFalse(alg.palindromo("Python"))

    def test_sem_letras_ou_numeros(self):
        self.assertRaises(ValueError, alg.palindromo, " ... ")

    @patch("builtins.input", side_effect=["7,5", "8", "10"])
    def test_virgula(self, entrada):
        self.assertEqual(executar("5"), "8,50")

    @patch("builtins.input", return_value="2.5")
    def test_paridade_exige_inteiro(self, entrada):
        self.assertRaises(ValueError, executar, "4")
