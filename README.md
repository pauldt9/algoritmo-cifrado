# Cifrado Feistel

Cifrador de archivos propio hecho en Python. Usa una red Feistel de 64 bits en modo CBC con relleno PKCS#7, claves derivadas con PBKDF2-SHA256 e integridad con HMAC-SHA256. Incluye una CLI, un sandbox para trabajar con archivos y una contraseña de recuperación (escrow).

## Requisitos
- Python 3.10 o superior
- matploit

## Ejecución
Ejecutar desde la carpeta raiz del proyecto

```bash
python -m src.cli init
python -m src.cli encrypt nota.txt
python -m src.cli decrypt nota.txt.enc
python -m src.cli test
```
