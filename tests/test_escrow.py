import os
import tempfile
import unittest
from src.escrow import crear_escrow, recuperar

class TestEscrow(unittest.TestCase):
    def test_escrow(self):
        with tempfile.TemporaryDirectory() as tmp:
            ruta = os.path.join(tmp, "recovery.enc")
            rec = crear_escrow("clave", ruta)
            self.assertEqual(recuperar(ruta, rec), "clave")
    
    def test_recuperacion_incorrecta(self):
        with tempfile.TemporaryDirectory() as tmp:
            ruta = os.path.join(tmp, "recovery.enc")
            crear_escrow("clave", ruta)
            with self.assertRaises(ValueError):
                recuperar(ruta, "otra contraseña")

if __name__ == "__main__":
    unittest.main()