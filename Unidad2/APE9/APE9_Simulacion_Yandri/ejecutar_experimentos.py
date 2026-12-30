"""Ejecutor multiplataforma del APE 9. Compila Java fuera del proyecto."""
import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from presentacion import console, mostrar

ROOT = Path(__file__).resolve().parent


def run(nombre, detallado, *args):
    resultado = subprocess.run([str(a) for a in args], cwd=ROOT, text=True, encoding="utf-8",
                               errors="replace", capture_output=True,
                               env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    if resultado.returncode:
        console.print(f"[bold red]Error: {nombre}[/]")
        if resultado.stdout:
            console.print(resultado.stdout.rstrip(), markup=False)
        if resultado.stderr:
            console.print(resultado.stderr.rstrip(), markup=False)
        raise subprocess.CalledProcessError(resultado.returncode, args)
    console.print(f"[green]OK[/] · {nombre}")
    if detallado:
        for s in (resultado.stdout, resultado.stderr):
            if s.strip():
                console.print(s.rstrip(), markup=False, highlight=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--semilla", type=int, default=42)
    parser.add_argument("--detallado", action="store_true")
    args = parser.parse_args()
    if not 0 <= args.semilla < 2**32:
        parser.error("La semilla debe estar entre 0 y 2^32-1.")
    console.print("[bold]APE 9 — ejecución y validación[/]")
    resultados, graficas = ROOT/"resultados", ROOT/"graficas"
    run("Pruebas unitarias Python", args.detallado, sys.executable, "tests/test_aceptacion.py")
    with tempfile.TemporaryDirectory(prefix="ape9_java_") as build:
        run("Compilación Java", args.detallado, "javac", "-encoding", "UTF-8", "-d", build,
            "java/AceptacionCore.java", "java/Main.java", "java/TestAceptacion.java")
        run("Pruebas Java", args.detallado, "java", "-cp", build, "TestAceptacion")
        run("Nueve escenarios Python", args.detallado, sys.executable, "python/main.py",
            "--salida", resultados/"python", "--semilla", args.semilla)
        run("Nueve escenarios Java", args.detallado, "java", "-cp", build, "Main",
            resultados/"java", args.semilla)
    run("Validación cruzada y tablas", args.detallado, sys.executable, "tests/validar_resultados.py",
        "--resultados", resultados, "--semilla", args.semilla)
    run("Generación de gráficas", args.detallado, sys.executable, "graficar_resultados.py",
        "--resultados", resultados, "--salida", graficas)
    mostrar(resultados, graficas, args.semilla)


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError, AssertionError) as exc:
        console.print(f"[bold red]El APE9 no pudo completarse: {exc}[/]")
        sys.exit(1)
