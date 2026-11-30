import argparse, os, sys, subprocess
from getpass import getpass
from pathlib import Path
from src.cifrador import cifrar, descifrar
from src.escrow import crear_escrow

RAIZ = Path(__file__).resolve().parent.parent
SANDBOX = RAIZ / "sandbox"

def _validar_ruta(nombre):
    ruta = (SANDBOX / nombre).resolve()
    if not ruta.is_relative_to(SANDBOX.resolve()):
        raise ValueError(f"Ruta no valida")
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
    print("Contraseña de recuperación (no se volverá a mostrar): ")
    print(recuperacion)

def cmd_encrypt(args):
    ruta = _validar_ruta(args.archivo)                       
    with open(ruta, "rb") as f:
        datos = f.read()

    c1 = getpass("Contraseña: ")
    c2 = getpass("Confirmar contraseña: ")
    if c1 != c2:
        print("Las contraseñas no coinciden")
        return

    cifrado = cifrar(datos, c1)
    salida = ruta.with_name(ruta.name + ".enc")
    with open(salida, "wb") as f:
        f.write(cifrado)
    print(f"Archivo cifrado: {salida.name}")

def cmd_decrypt(args):
    ruta = _validar_ruta(args.archivo)
    with open(ruta, "rb") as f:
        datos = f.read()
    
    c = getpass("Contraseña: ")
    descifrado = descifrar(datos, c)

    salida = ruta.with_suffix(".dec")
    with open(salida, "wb") as f:
        f.write(descifrado)
    print(f"Archivo descifrado: {salida.name}")

def cmd_test(args):
    subprocess.run([sys.executable, "-m", "unittest"], cwd=RAIZ)

def main():
    parser = argparse.ArgumentParser(description="Cifrador de bloques Feistel")
    sub = parser.add_subparsers(dest="comando", required=True)

    sub.add_parser("init").set_defaults(func=cmd_init)
    p = sub.add_parser("encrypt")
    p.add_argument("archivo")
    p.set_defaults(func=cmd_encrypt)
    p = sub.add_parser("decrypt")
    p.add_argument("archivo")
    p.set_defaults(func=cmd_decrypt)
    p = sub.add_parser("test")
    p.set_defaults(func=cmd_test)
    args = parser.parse_args()

    try:
        args.func(args)
    except (ValueError, FileNotFoundError) as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()