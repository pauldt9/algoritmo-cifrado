import random
import unittest
from src.feistel import cifrar_bloque, descifrar_bloque
from src.feistel import SBOX

class TestFeistel(unittest.TestCase):
    def test_ida_y_vuelta(self):
        for _ in range(1000):
            L = random.getrandbits(32)
            R = random.getrandbits(32)
            subclaves = [random.getrandbits(32) for _ in range(16)]
            c = cifrar_bloque(L, R, subclaves)
            self.assertEqual(descifrar_bloque(*c, subclaves), (L, R))
    
    def test_sbox_es_permutacion(self):
        self.assertEqual(sorted(SBOX), list(range(256)))

if __name__ == "__main__":
    unittest.main()