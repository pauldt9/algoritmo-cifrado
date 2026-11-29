import os
import hmac
import hashlib
from src.keys import derivar_claves
from src.modes import cifrar_cbc, descifrar_cbc

def cifrar(datos, contrasena):
    salt = os.urandom(16)
    iv = os.urandom(8)

    subclaves, clave_mac = derivar_claves(contrasena, salt)
    cifrado = cifrar_cbc(datos, subclaves, iv)

    mensaje = salt + iv + cifrado
    mac = hmac.new(clave_mac, mensaje, hashlib.sha256).digest()
    return mensaje + mac

def descifrar(datos, contrasena):
    mac_recibido = datos[-32:]
    mensaje = datos[:-32]

    salt = mensaje[:16]
    iv = mensaje[16:24]
    cifrado = mensaje[24:]

    subclaves, clave_mac = derivar_claves(contrasena, salt)
    mac_calculado =  hmac.new(clave_mac, mensaje, hashlib.sha256).digest()

    if not hmac.compare_digest(mac_recibido, mac_calculado):
        raise ValueError("MAC inválido")

    return descifrar_cbc(cifrado, subclaves, iv)