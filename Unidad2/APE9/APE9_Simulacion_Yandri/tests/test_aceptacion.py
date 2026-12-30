"""Pruebas unitarias deterministas del núcleo Python."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from aceptacion_core import LCG, Modelo, MODELOS, simular, MODULO


class TestAceptacion(unittest.TestCase):
    def test_lcg_secuencia_conocida(self):
        rng = LCG(42)
        esperados = [1083814273, 378494188, 2479403867, 955863294]
        for estado in esperados:
            e, u = rng.uniforme()
            self.assertEqual(e, estado)
            self.assertEqual(u, (estado + 0.5)/MODULO)
            self.assertTrue(0 < u < 1)

    def test_lcg_semillas_invalidas(self):
        for s in (-1, MODULO, 1.2):
            with self.assertRaises(ValueError):
                LCG(s)

    def test_modelos_y_eficiencias(self):
        self.assertEqual([m.m for m in MODELOS], [2, 3, 1.5])
        self.assertEqual([m.eficiencia_teorica for m in MODELOS], [0.5, 1/3, 2/3])

    def test_envolvente(self):
        for modelo in MODELOS:
            for i in range(1001):
                x = i/1000
                self.assertLessEqual(modelo.f(x), modelo.m*modelo.g(x) + 1e-14)
                if modelo.g(x) > 0:
                    self.assertAlmostEqual(modelo.probabilidad(x),
                                           modelo.f(x)/(modelo.m*modelo.g(x)))

    def test_transformacion_propuesta(self):
        self.assertEqual(MODELOS[0].candidato(0.25), 0.25)
        self.assertEqual(MODELOS[2].candidato(0.25), 0.5)

    def test_criterio_inclusivo(self):
        for modelo in MODELOS:
            x = 0.4
            r = modelo.probabilidad(x)
            self.assertTrue(modelo.aceptar(x, r))
            self.assertFalse(modelo.aceptar(x, r + 0.01))

    def test_n_candidatos_y_reproducibilidad(self):
        for m in MODELOS:
            a = list(simular(m, 20))
            b = list(simular(m, 20))
            self.assertEqual(a, b)
            self.assertEqual(len(a), 20)
            self.assertEqual([c.indice for c in a], list(range(1, 21)))
            self.assertTrue(all(c.aceptado == (c.u <= c.probabilidad) for c in a))

    def test_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            Modelo("imposible", 1, 2)
        with self.assertRaises(ValueError):
            list(simular(MODELOS[0], 0))
        with self.assertRaises(ValueError):
            MODELOS[0].candidato(1)
        with self.assertRaises(ValueError):
            MODELOS[0].aceptar(0.5, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
