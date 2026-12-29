"""Ejecutor multiplataforma: pruebas, compilación, experimentos y gráficas."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile
from presentacion import console, encabezado, mostrar_resultados

ROOT = Path(__file__).resolve().parent


def run(nombre, detallado, *args):
    comando = [str(x) for x in args]
    try:
        resultado = subprocess.run(comando, cwd=ROOT, check=True,
                                   capture_output=True, text=True)
    except subprocess.CalledProcessError as exc:
        console.print(f'[bold red]✗ {nombre}[/]')
        for salida in (exc.stdout, exc.stderr):
            if salida:
                console.print(salida.rstrip(), markup=False, highlight=False)
        raise
    except OSError as exc:
        console.print(f'[bold red]✗ {nombre}: [/]', str(exc), markup=True)
        raise
    console.print(f'  [green]✓[/] {nombre}')
    if detallado and resultado.stdout:
        console.print(resultado.stdout.rstrip(), markup=False, highlight=False)
    # En modo normal se omite el informe rutinario de unittest;
    # los fallos de cualquier proceso siempre se muestran.
    if resultado.stderr and (detallado or nombre != 'Pruebas unitarias'):
        console.print(resultado.stderr.rstrip(), markup=False, highlight=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--detallado', action='store_true', help='Mostrar también la salida original de los procesos.')
    args = parser.parse_args()
    encabezado()
    run('Pruebas unitarias', args.detallado, sys.executable, 'tests/test_transformada.py')
    with tempfile.TemporaryDirectory() as build:
        run('Compilación de Java', args.detallado, 'javac', '-d', build, 'java/TransformadaCore.java', 'java/Main.java')
        run('Generación de variables en Python', args.detallado, sys.executable, 'python/main.py')
        run('Generación de variables en Java', args.detallado, 'java', '-cp', build, 'Main', 10000, 42, ROOT/'resultados/java')
    run('Validación cruzada de resultados', args.detallado, sys.executable, 'tests/validar_resultados.py')
    run('Generación de tres gráficas', args.detallado, sys.executable, 'graficar_resultados.py')
    mostrar_resultados(ROOT)


if __name__ == '__main__':
    try:
        main()
    except (subprocess.CalledProcessError, OSError):
        console.print('[bold red]APE8 no pudo completarse. Revisa el diagnóstico anterior.[/]')
        sys.exit(1)
