import subprocess
from pathlib import Path

def test_archivo_existente(tmp_path):
    # Crear archivo temporal
    archivo = tmp_path / "ejemplo.txt"
    archivo.write_text("Hola mundo")

    # Ejecutar el script con subprocess
    resultado = subprocess.run(
        ["python3", "analizador.py", str(archivo)],
        capture_output=True,
        text=True
    )

    # Comprobar salida esperada
    assert "Líneas" in resultado.stdout
    assert "Palabras" in resultado.stdout
    assert "Caracteres" in resultado.stdout

def test_archivo_inexistente():
    resultado = subprocess.run(
        ["python3", "analizador.py", "no_existe.txt"],
        capture_output=True,
        text=True
    )

    # Comprobar que aparece el mensaje de error
    assert "no existe" in resultado.stderr.lower() or "error" in resultado.stderr.lower()

