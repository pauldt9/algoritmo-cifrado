# Instrucciones de uso
Todos los comandos se ejecutan desde la carpeta raíz del proyecto.

## 1. Preparación
Ejecutar: pip install matplotlib

## 2. Inicializar
Ejecutar: python -m src.cli init

Pide una contraseña principal y crea escrow/recovery.enc. Al terminar muestra una contraseña de recuperación. Recordatorio: Guardar la contraseña porque no se volverá a mostrar.

## 3. Cifrar
Poner el archivo dentro de la carpeta sandbox y ejecutar:
python -m src.cli encrypt nota.txt

Esto genera sandbox/nota.txt.enc

## 4. Descifrar un archivo
Ejecutar: python -m src.cli decrypt nota.txt.enc

Esto genera sandbox/nota.txt.dec. En caso de que la contraseña sea incorrecta o el archivo sea modificado, da error.

## 5. Recuperar la contraseña principal
Ejecutar: python -m src.cli recover

Pide la contraseña de recuperación de recuperación y muestra la contraseña principal.

## 6. Pruebas unitarias
Ejecutar: python -m src.cli test

## 7. Métricas 
Ejecutar: python src/metricas.py

Escribe los resultados en execution.log y los gráficos en la carpeta docs/graficos.