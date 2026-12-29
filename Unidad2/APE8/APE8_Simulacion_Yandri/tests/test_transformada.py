import math
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from transformada_core import *

class TestCore(unittest.TestCase):
    def test_uniformes(self):
        u=generar_uniformes(10000,42)
        self.assertEqual(len(u),10000)
        self.assertTrue(all(0<x<1 for x in u))
        self.assertEqual(u[0],(1083814273+.5)/M)
        self.assertEqual(u,generar_uniformes(10000,42))
    def test_inversa(self):
        self.assertAlmostEqual(transformada_inversa(.5,.5),2*math.log(2))
        self.assertAlmostEqual(transformada_inversa(.5,2),math.log(2)/2)
    def test_invalidos(self):
        for t in [0,-1,float('nan'),float('inf')]:
            with self.assertRaises(ValueError): transformada_inversa(.5,t)
        for u in [0,1,-.1,float('nan')]:
            with self.assertRaises(ValueError): transformada_inversa(u,1)
        with self.assertRaises(ValueError): generar_uniformes(0)
    def test_estadisticas(self):
        self.assertEqual(calcular_media([1,2,3]),2)
        self.assertAlmostEqual(calcular_varianza([1,2,3]),2/3)
        self.assertAlmostEqual(error_porcentual(1.1,1),10)
if __name__=='__main__': unittest.main()
