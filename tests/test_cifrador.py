import os
import unittest
from src.cifrador import cifrar, descifrar

class TestCifrador(unittest.TestCase):
    def test_cifrar_descifrar(self):
        for n in range(0, 40):
            datos = os.urandom(n)
            cifrado = cifrar(datos, "mi clave")
            self.assertEqual(descifrar(cifrado, "mi clave"), datos)

if __name__ == "__main__":
    unittest.main()