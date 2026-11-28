import os
from src.keys import derivar_subclaves
from src.modes import cifrar_cbc, descifrar_cbc

def cifrar(datos, contrasena):
    salt = os.urandom(16)
    iv = os.urandom(8)

    subclaves = derivar_subclaves(contrasena, salt)
    cifrado = cifrar_cbc(datos, subclaves, iv)
    return salt + iv + cifrado

def descifrar(datos, contrasena):
    salt = datos[:16]
    iv = datos[16:24]

    cifrado = datos[24:]
    subclaves = derivar_subclaves(contrasena, salt)
    return descifrar_cbc(cifrado, subclaves, iv)