import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "exercicios"))
from logica import busca_linear, contar_vogais, fatorial, maior_numero, media, situacao


class TestLogica(unittest.TestCase):
    def test_media_e_situacao(self):
        self.assertEqual(media([6, 8, 10]), 8)
        self.assertEqual(situacao([6, 8, 10]), "aprovado")
        self.assertEqual(situacao([2, 4]), "recuperação")

    def test_maior_numero(self):
        self.assertEqual(maior_numero([3, 9, 4]), 9)

    def test_vogais(self):
        self.assertEqual(contar_vogais("Paulo Rogério"), 7)

    def test_fatorial(self):
        self.assertEqual(fatorial(0), 1)
        self.assertEqual(fatorial(5), 120)

    def test_busca(self):
        self.assertEqual(busca_linear(["a", "b", "c"], "b"), 1)
        self.assertEqual(busca_linear(["a"], "z"), -1)


if __name__ == "__main__":
    unittest.main()
