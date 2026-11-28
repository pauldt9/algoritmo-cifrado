import hashlib

def derivar_subclaves(contrasena, salt):
    bytes_clave = hashlib.pbkdf2_hmac('sha256', contrasena.encode(), salt, 100_000, dklen=64)
    subclaves = []

    for i in range(0, 64, 4):
        bloque = bytes_clave[i:i+4]
        subclave = int.from_bytes(bloque, 'big')
        subclaves.append(subclave)
    
    return subclaves