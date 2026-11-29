MASK32 = 0xFFFFFFFF  # Mantener los números en 32 bits
SBOX = [pow(45, i, 257) % 256 for i in range(256)]

def rotl32(x, n):
    return ((x << n) | (x >> (32 - n))) & MASK32  # Rotación a la izquierda de 32 bits

def F(r, subclave):
    x = (r + subclave) & MASK32  # Suma módulo 2^32
    b = x.to_bytes(4, "big")  # Convierte a bytes
    s = bytes(SBOX[byte] for byte in b)  # Sustitución usando SBOX
    y = int.from_bytes(s, "big")  # Convierte de nuevo a entero
    return rotl32(y, 5) # Rotación a la izquierda de 5 bits. Se puede cambiar el número de bits.

def cifrar_bloque(L, R, subclaves):
    nuevo_L = L
    nuevo_R = R

    for k in subclaves:
        temp = nuevo_R # Se almacena el valor anterior de R.
        nuevo_R = nuevo_L ^ F(temp, k) # Hace la comparación XOR entre L y el resultado de F(temp, k).
        nuevo_L = temp # Se asigna el valor anterior de R a L.
    
    return nuevo_L, nuevo_R

def descifrar_bloque(L, R, subclaves):
    nuevo_L = L
    nuevo_R = R

    for k in reversed(subclaves):
        temp = nuevo_L # Se almacena el valor anterior de L.
        nuevo_L = nuevo_R ^ F(temp, k) # Hace la comparación XOR entre R y el resultado de F(temp, k).
        nuevo_R = temp # Se asigna el valor anterior de L a R.

    return nuevo_L, nuevo_R
