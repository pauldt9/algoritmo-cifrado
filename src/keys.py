import hashlib

def derivar_subclaves(contrasena, salt):
    subclaves, _ = derivar_claves(contrasena, salt)
    return subclaves

def derivar_claves(contrasena, salt):
    bytes_clave = hashlib.pbkdf2_hmac('sha256', contrasena.encode(), salt, 100_000, dklen=96)
    subclaves = []

    for i in range(0, 64, 4):
        bloque = bytes_clave[i:i+4]
        subclave = int.from_bytes(bloque, 'big')
        subclaves.append(subclave)
    
    clave_mac = bytes_clave[64:]
    return subclaves, clave_mac
