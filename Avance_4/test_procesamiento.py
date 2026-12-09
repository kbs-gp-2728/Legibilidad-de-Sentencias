import unittest
from procesamiento import corregir_oraciones


class PruebasProcesamiento(unittest.TestCase):

    def test_abreviatura_articulo(self):
        oraciones = ["Art.", "76 de la Constitución."]
        resultado = corregir_oraciones(oraciones)
        self.assertEqual(len(resultado), 1)

    def test_oraciones_normales(self):
        oraciones = ["El tribunal analiza.", "La jueza resuelve."]
        resultado = corregir_oraciones(oraciones)
        self.assertEqual(resultado, oraciones)

    def test_abreviatura_minuscula(self):
        oraciones = ["Según el art.", "76 de la Constitución."]
        resultado = corregir_oraciones(oraciones)
        self.assertEqual(len(resultado), 1)

    def test_texto_vacio(self):
        self.assertEqual(corregir_oraciones([]), [])


if __name__ == "__main__":
    unittest.main()
