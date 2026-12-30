"""Ejecuta los nueve escenarios en Python y exporta cada candidato."""
import argparse
import csv
from pathlib import Path
from aceptacion_core import MODELOS, TAMANOS, SEMILLA, simular

COLUMNAS = ("indice", "estado_x", "estado_u", "x", "u", "probabilidad", "aceptado")


def ejecutar(salida: Path, semilla: int) -> None:
    salida.mkdir(parents=True, exist_ok=True)
    print(f"PYTHON | Semilla = {semilla}")
    for modelo in MODELOS:
        for n in TAMANOS:
            archivo = salida / f"{modelo.nombre}_{n}.csv"
            aceptados = 0
            with archivo.open("w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f, lineterminator="\n")
                writer.writerow(COLUMNAS)
                for c in simular(modelo, n, semilla):
                    writer.writerow((c.indice, c.estado_x, c.estado_u, c.x, c.u,
                                     c.probabilidad, int(c.aceptado)))
                    aceptados += int(c.aceptado)
            print(f"{modelo.nombre:21s} N={n:5d} A={aceptados:5d} R={n-aceptados:5d}"
                  f" E={100*aceptados/n:6.2f}%")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--salida", type=Path, required=True)
    parser.add_argument("--semilla", type=int, default=SEMILLA)
    args = parser.parse_args()
    ejecutar(args.salida, args.semilla)
