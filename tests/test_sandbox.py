import unittest
from src.sandbox import validar_ruta, SANDBOX

class TestSandbox(unittest.TestCase):
    def test_ruta_valida(self):
        ruta = validar_ruta("nota.txt")
        self.assertTrue(ruta.is_relative_to(SANDBOX.resolve()))

    def test_subcarpeta(self):
        ruta = validar_ruta("sub/nota.txt")
        self.assertTrue(ruta.is_relative_to(SANDBOX.resolve()))

    def test_fuera_del_sandbox(self):
        with self.assertRaises(ValueError):
            validar_ruta("../x.txt")

    def test_ruta_absoluta(self):
        with self.assertRaises(ValueError):
            validar_ruta(r"C:\Windows\prueba.txt")

    def test_disfraz(self):
        with self.assertRaises(ValueError):
            validar_ruta("sub/../../x.txt")

    def test_rodeo_valido(self):
        ruta = validar_ruta("sub/../nota.txt")    
        self.assertTrue(ruta.is_relative_to(SANDBOX.resolve()))

if __name__ == "__main__":
    unittest.main()