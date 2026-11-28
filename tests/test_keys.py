import os
import unittest
from src.keys import derivar_subclaves

class TestKeys(unittest.TestCase):
    def test_determinista(self):
        salt = os.urandom(16)
        a = derivar_subclaves("prueba", salt)
        b = derivar_subclaves("prueba", salt)
        self.assertEqual(a, b)

    def test_salt_distinto(self):
        salt1 = os.urandom(16)
        salt2 = os.urandom(16)
        a = derivar_subclaves("prueba", salt1)
        b = derivar_subclaves("prueba", salt2)
        self.assertNotEqual(a, b)

    # Verifica que la cantidad de subclaves derivadas sea 16.
    def test_cantidad(self):
        subclaves = derivar_subclaves("prueba", os.urandom(16))
        self.assertEqual(len(subclaves), 16) 

if __name__ == "__main__":
    unittest.main()