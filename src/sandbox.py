from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SANDBOX = RAIZ / "sandbox"

def validar_ruta(nombre):
    ruta = (SANDBOX / nombre).resolve()
    if not ruta.is_relative_to(SANDBOX.resolve()):
        raise ValueError(f"Ruta no valida")
    return ruta