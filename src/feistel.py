MASK32 = 0xFFFFFFFF  # Mantener los números en 32 bits

def F(r, subclave):
    return (r + subclave) & MASK32 # Suma r y subclave, y evita que se exceda de 32 bits.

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
