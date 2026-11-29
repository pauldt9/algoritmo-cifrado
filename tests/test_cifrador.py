import os
import unittest
from src.cifrador import cifrar, descifrar

class TestCifrador(unittest.TestCase):
    def test_cifrar_descifrar(self):
        for n in range(0, 40):
            datos = os.urandom(n)
            cifrado = cifrar(datos, "mi clave")
            self.assertEqual(descifrar(cifrado, "mi clave"), datos)

    def test_archivo_alterado(self):
        cifrado = bytearray(cifrar(b"hola mundo", "clave"))
        cifrado[20] ^= 1
        with self.assertRaises(ValueError):
            descifrar(bytes(cifrado), "clave")

    def test_contrasena_incorrecta(self):
        cifrado = cifrar(b"hola mundo", "clave")
        with self.assertRaises(ValueError):
            descifrar(cifrado, "otra clave")

if __name__ == "__main__":
    unittest.main()