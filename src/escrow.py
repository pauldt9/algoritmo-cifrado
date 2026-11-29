import secrets
from src.cifrador import cifrar, descifrar

def crear_escrow(contrasena, ruta_salida):
    contrasena_recuperacion = secrets.token_urlsafe(16)
    cifrado = cifrar(contrasena.encode(), contrasena_recuperacion)
    
    with open(ruta_salida, "wb") as f:
        f.write(cifrado)
    
    return contrasena_recuperacion
    
def recuperar(ruta_escrow, contrasena_recuperacion):
    with open(ruta_escrow, "rb") as f:
        cifrado = f.read()

    return descifrar(cifrado, contrasena_recuperacion).decode()
