from src.feistel import cifrar_bloque, descifrar_bloque

# Bytes a enteros
def bloque_a_enteros(bloque):

    L = int.from_bytes(bloque[:4], "big")
    R = int.from_bytes(bloque[4:], "big")
    return L, R

# Enteros a bytes
def enteros_a_bloque(L, R):
    return L.to_bytes(4, "big") + R.to_bytes(4, "big")

def agregar_padding(datos):
    faltantes = 8 - (len(datos) % 8) # Cuantos bytes faltan para completar un bloque de 8 bytes.
    return datos + bytes([faltantes] * faltantes) # Agrega relleno de bytes con el valor de la cantidad de bytes faltantes.

def quitar_padding(datos):
    cantidad = datos[-1] # Ultimo numero
    return datos[:-cantidad] # Corta a los datos

def cifrar_cbc(datos, subclaves, iv):
    datos = agregar_padding(datos) 
    anterior = iv
    resultado = b""

    for i in range(0, len(datos), 8):
        bloque = datos[i:i+8]
        L, R = bloque_a_enteros(bloque)
        La, Ra = bloque_a_enteros(anterior) # Bloques anteriores

        # Se aplica XOR entre el bloque actual y el bloque anterior.
        XL = L ^ La 
        XR = R ^ Ra

        Lc, Rc = cifrar_bloque(XL, XR, subclaves) # Se cifran los bloques resultantes del XOR.
        bloque_cifrado = enteros_a_bloque(Lc, Rc)
        resultado += bloque_cifrado
        anterior = bloque_cifrado

    return resultado

def descifrar_cbc(datos_cifrados, subclaves, iv):
    anterior = iv
    resultado = b""

    for i in range(0, len(datos_cifrados), 8):
        bloque = datos_cifrados[i:i+8]
        L, R = bloque_a_enteros(bloque)
        La, Ra = bloque_a_enteros(anterior) # Bloques anteriores
        Ld, Rd = descifrar_bloque(L, R, subclaves)
        
        XL = Ld ^ La
        XR = Rd ^ Ra 

        bloque_descifrado = enteros_a_bloque(XL, XR)
        resultado += bloque_descifrado
        anterior = bloque

    return quitar_padding(resultado)