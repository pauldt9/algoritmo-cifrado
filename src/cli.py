import argparse, os, sys, subprocess
from getpass import getpass
from pathlib import Path
from src.cifrador import cifrar, descifrar
from src.escrow import crear_escrow

RAIZ = Path(__file__).resolve().parent.parent
SANDBOX = RAIZ / "sandbox"

def _validar_ruta_provisional(nombre):
    ruta = (SANDBOX / nombre).resolve()
    if not ruta.is_relative_to(SANDBOX.resolve()):
        raise ValueError(f"Ruta no valida {ruta}")
    return ruta

def cmd_init(args):
    os.makedirs(SANDBOX, exist_ok=True)
    os.makedirs(RAIZ / "escrow", exist_ok=True)

    c1 = getpass("Contraseña: ")
    c2 = getpass("Confirmar contraseña: ")
    if c1 != c2:
        print("Las contraseñas no coinciden")
        return

    recuperacion = crear_escrow(c1, RAIZ / "escrow" / "recovery.enc")      
    print(f"Contraseña de recuperación (no se volverá a mostrar): ")
    print(recuperacion)

def main():
    parser = argparse.ArgumentParser(description="Cifrador de bloques Feistel")
    sub = parser.add_subparsers(dest="comando", required=True)

    sub.add_parser("init").set_defaults(func=cmd_init)

    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()