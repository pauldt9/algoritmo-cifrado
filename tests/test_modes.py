import os
import unittest
import random
from src.modes import bloque_a_enteros, enteros_a_bloque
from src.modes import bloque_a_enteros, enteros_a_bloque, agregar_padding, quitar_padding
from src.modes import cifrar_cbc, descifrar_cbc

class TestModes(unittest.TestCase):
    def test_ida_y_vuelta(self):
        bloque = b"HOLAMUND"
        self.assertEqual(enteros_a_bloque(*bloque_a_enteros(bloque)), bloque)

    def test_bloques_aleatorios(self):
        for _ in range(1000):
            bloque = os.urandom(8)
            self.assertEqual(enteros_a_bloque(*bloque_a_enteros(bloque)), bloque)

    def test_padding(self):
        for n in range(0, 40):
            datos = os.urandom(n)
            con_padding = agregar_padding(datos)
            # Verifica que sea multiplo de 8.
            self.assertEqual(len(con_padding) % 8, 0)
            # Verifica que al quitar el padding se obtenga el mismo resultado.
            self.assertEqual(quitar_padding(con_padding), datos)

    def test_cbc(self):
        subclaves = [random.getrandbits(32) for _ in range(16)]
        iv = os.urandom(8)
        for n in range(0, 40):
            datos = os.urandom(n)
            cifrado = cifrar_cbc(datos, subclaves, iv)
            self.assertEqual(descifrar_cbc(cifrado, subclaves, iv), datos)


if __name__ == "__main__":
    unittest.main()