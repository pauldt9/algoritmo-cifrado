import math
import os
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.cifrador import cifrar, descifrar
from src.feistel import cifrar_bloque
from src.keys import derivar_claves
from src.modes import bloque_a_enteros, enteros_a_bloque, cifrar_cbc

RAIZ = Path(__file__).resolve().parent.parent
SALIDA_GRAFICOS = RAIZ / "docs" / "graficos"
LOG_PATH = RAIZ / "execution.log"


def log(mensaje):
    marca = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = f"[{marca}] {mensaje}"
    print(linea)
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(linea + "\n")


def distancia_hamming_bits(b1: bytes, b2: bytes) -> int:
    return sum((x ^ y).bit_count() for x, y in zip(b1, b2))


def test_avalancha_texto_plano(iteraciones=500):
    """Mide el efecto avalancha al invertir 1 bit en un bloque de 64 bits (texto plano)."""
    salt = os.urandom(16)
    subclaves, _ = derivar_claves("ClaveDePruebaAvalancha2026!", salt)
    porcentajes = []

    for _ in range(iteraciones):
        bloque = bytearray(os.urandom(8))
        L1, R1 = bloque_a_enteros(bytes(bloque))
        c1 = enteros_a_bloque(*cifrar_bloque(L1, R1, subclaves))

        # Invertir 1 bit aleatorio
        byte_idx = os.urandom(1)[0] % 8
        bit_idx = os.urandom(1)[0] % 8
        bloque_mod = bytearray(bloque)
        bloque_mod[byte_idx] ^= (1 << bit_idx)

        L2, R2 = bloque_a_enteros(bytes(bloque_mod))
        c2 = enteros_a_bloque(*cifrar_bloque(L2, R2, subclaves))

        diff_bits = distancia_hamming_bits(c1, c2)
        porcentajes.append((diff_bits / 64.0) * 100.0)

    promedio = sum(porcentajes) / len(porcentajes)
    return promedio, min(porcentajes), max(porcentajes), porcentajes


def test_avalancha_clave(iteraciones=500):
    """Mide el efecto avalancha al invertir 1 bit en una subclave (simulando cambio de 1 bit en material de clave)."""
    porcentajes = []

    for _ in range(iteraciones):
        bloque = os.urandom(8)
        L, R = bloque_a_enteros(bloque)
        salt = os.urandom(16)
        subclaves1, _ = derivar_claves("ClaveBase2026!", salt)
        subclaves2 = list(subclaves1)

        # Invertir 1 bit en una de las 16 subclaves
        idx_k = os.urandom(1)[0] % 16
        bit_idx = os.urandom(1)[0] % 32
        subclaves2[idx_k] ^= (1 << bit_idx)

        c1 = enteros_a_bloque(*cifrar_bloque(L, R, subclaves1))
        c2 = enteros_a_bloque(*cifrar_bloque(L, R, subclaves2))

        diff_bits = distancia_hamming_bits(c1, c2)
        porcentajes.append((diff_bits / 64.0) * 100.0)

    promedio = sum(porcentajes) / len(porcentajes)
    return promedio, min(porcentajes), max(porcentajes), porcentajes


def entropia_shannon(datos: bytes) -> float:
    if not datos:
        return 0.0
    total = len(datos)
    conteos = Counter(datos)
    entropia = 0.0
    for count in conteos.values():
        p = count / total
        entropia -= p * math.log2(p)
    return entropia


def medir_performance(tamanos_kb=(1, 10, 50, 100, 500), repeticiones=5):
    """Mide tiempos promedio de cifrado y descifrado (incluyendo PBKDF2 y solo núcleo CBC)."""
    resultados = []
    contrasena = "PasswordPerformance2026!"

    for kb in tamanos_kb:
        datos = os.urandom(kb * 1024)
        tiempos_cif = []
        tiempos_dec = []

        for _ in range(repeticiones):
            t0 = time.perf_counter()
            enc = cifrar(datos, contrasena)
            t1 = time.perf_counter()
            dec = descifrar(enc, contrasena)
            t2 = time.perf_counter()

            assert dec == datos
            tiempos_cif.append((t1 - t0) * 1000.0)  # ms
            tiempos_dec.append((t2 - t1) * 1000.0)  # ms

        prom_cif = sum(tiempos_cif) / repeticiones
        prom_dec = sum(tiempos_dec) / repeticiones
        resultados.append((kb, prom_cif, prom_dec))

    return resultados


def generar_graficos(texto_plano: bytes, texto_cifrado: bytes, avalancha_pt, perf_resultados):
    os.makedirs(SALIDA_GRAFICOS, exist_ok=True)

    # 1. Histograma de bytes (Texto plano vs Texto cifrado)
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    axes[0].hist(list(texto_plano), bins=256, range=(0, 255), color="#3b82f6", alpha=0.85)
    axes[0].set_title("Histograma de Bytes - Texto Plano")
    axes[0].set_xlabel("Valor de Byte (0-255)")
    axes[0].set_ylabel("Frecuencia")

    axes[1].hist(list(texto_cifrado), bins=256, range=(0, 255), color="#10b981", alpha=0.85)
    axes[1].set_title("Histograma de Bytes - Texto Cifrado")
    axes[1].set_xlabel("Valor de Byte (0-255)")
    axes[1].set_ylabel("Frecuencia")

    plt.tight_layout()
    plt.savefig(SALIDA_GRAFICOS / "histograma_bytes.png", dpi=150)
    plt.close()

    # 2. Distribución del efecto avalancha
    plt.figure(figsize=(8, 4.5))
    plt.hist(avalancha_pt, bins=20, color="#6366f1", edgecolor="white", alpha=0.9)
    plt.axvline(50.0, color="#ef4444", linestyle="--", label="Ideal teórico (50%)")
    plt.title("Distribución del Efecto Avalancha (Cambio de 1 bit en texto plano)")
    plt.xlabel("Porcentaje de bits modificados (%)")
    plt.ylabel("Frecuencia (ensayos)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(SALIDA_GRAFICOS / "efecto_avalancha.png", dpi=150)
    plt.close()

    # 3. Performance (Tiempos de ejecución)
    tamanos = [r[0] for r in perf_resultados]
    t_cif = [r[1] for r in perf_resultados]
    t_dec = [r[2] for r in perf_resultados]

    plt.figure(figsize=(8, 4.5))
    plt.plot(tamanos, t_cif, marker="o", label="Cifrado (ms)")
    plt.plot(tamanos, t_dec, marker="s", label="Descifrado (ms)")
    plt.title("Tiempo de Ejecución vs Tamaño de Archivo")
    plt.xlabel("Tamaño de entrada (KB)")
    plt.ylabel("Tiempo promedio (ms)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(SALIDA_GRAFICOS / "performance_tiempos.png", dpi=150)
    plt.close()


def ejecutar_todo():
    log("=== INICIO DE EVALUACIÓN DE MÉTRICAS CRIPTOGRÁFICAS ===")

    # 1. Avalancha
    prom_pt, min_pt, max_pt, lista_pt = test_avalancha_texto_plano(500)
    log(f"Avalancha (1 bit texto plano, 500 pruebas): Promedio={prom_pt:.2f}%, Min={min_pt:.2f}%, Max={max_pt:.2f}%")

    prom_k, min_k, max_k, _ = test_avalancha_clave(500)
    log(f"Avalancha (1 bit en subclave, 500 pruebas): Promedio={prom_k:.2f}%, Min={min_k:.2f}%, Max={max_k:.2f}%")

    # 2. Entropía (sobre texto repetitivo realista de 16 KB)
    texto_prueba = (b"Criptografia Aplicada UABCS - Proyecto Final Feistel 64 bits CBC HMAC. " * 240)
    cifrado_completo = cifrar(texto_prueba, "ClaveEntropia2026!")
    # Cuerpo cifrado puro (sin salt de 16B, IV de 8B ni MAC de 32B)
    solo_ciphertext = cifrado_completo[24:-32]

    ent_plano = entropia_shannon(texto_prueba)
    ent_cif = entropia_shannon(solo_ciphertext)
    log(f"Entropía Shannon texto plano ({len(texto_prueba)} bytes): {ent_plano:.4f} bits/byte")
    log(f"Entropía Shannon texto cifrado ({len(solo_ciphertext)} bytes): {ent_cif:.4f} bits/byte (Ideal: 8.0000)")

    # 3. Performance
    perf = medir_performance(tamanos_kb=(1, 10, 50, 100, 500), repeticiones=5)
    for kb, tc, td in perf:
        log(f"Performance {kb:>3} KB -> Cifrado: {tc:7.2f} ms | Descifrado: {td:7.2f} ms")

    # 4. Gráficos
    try:
        generar_graficos(texto_prueba, solo_ciphertext, lista_pt, perf)
        log(f"Gráficos guardados en: {SALIDA_GRAFICOS}")
    except Exception as e:
        log(f"No se pudieron generar gráficos (verifica matplotlib): {e}")

    log("=== FIN DE EVALUACIÓN DE MÉTRICAS ===")


if __name__ == "__main__":
    ejecutar_todo()