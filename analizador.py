#!/usr/bin/env python3
import sys
from pathlib import Path

def analizar_archivo(ruta):
    archivo = Path(ruta)
    if not archivo.exists():
        # Enviar el error a stderr y salir con código 1
        sys.stderr.write(f"❌ El archivo '{ruta}' no existe.\n")
        sys.exit(1)

    contenido = archivo.read_text(errors='ignore')
    lineas = contenido.count('\n') + 1
    palabras = len(contenido.split())
    caracteres = len(contenido)

    print(f"📄 Archivo: {ruta}")
    print(f"➡ Líneas: {lineas}")
    print(f"➡ Palabras: {palabras}")
    print(f"➡ Caracteres: {caracteres}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.stderr.write("Uso: python analizador.py <archivo.txt>\n")
        sys.exit(1)
    else:
        analizar_archivo(sys.argv[1])


