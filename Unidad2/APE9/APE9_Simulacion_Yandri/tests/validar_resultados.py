"""Audita cada candidato y genera tablas y diagnóstico estadístico."""
from pathlib import Path
import argparse
import csv
import sys
import math
import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from aceptacion_core import MODELOS, TAMANOS, SEMILLA

COLUMNAS = ["indice", "estado_x", "estado_u", "x", "u", "probabilidad", "aceptado"]
NUMERICAS = ["x", "u", "probabilidad"]


def leer(path):
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNAS:
            raise AssertionError(f"Columnas inesperadas: {path}")
        filas = []
        for row in reader:
            filas.append({k: float(row[k]) if k in NUMERICAS else int(row[k]) for k in COLUMNAS})
    return pd.DataFrame(filas, columns=COLUMNAS)


def validar(d, modelo, n, semilla):
    if len(d) != n:
        raise AssertionError(f"Cantidad incorrecta en {modelo.nombre}/{n}")
    np.testing.assert_array_equal(d.indice, np.arange(1, n+1))
    if not d.aceptado.isin([0, 1]).all():
        raise AssertionError("Estado de aceptación inválido.")
    # Reconstrucción independiente de la secuencia de 32 bits.
    estados = np.empty((n, 2), dtype=np.uint64)
    s = semilla
    for i in range(n):
        for j in range(2):
            s = (1664525*s + 1013904223) % 4294967296
            estados[i, j] = s
    np.testing.assert_array_equal(d[["estado_x", "estado_u"]].to_numpy(), estados)
    v = (estados[:, 0] + 0.5) / 4294967296
    u = (estados[:, 1] + 0.5) / 4294967296
    x = v if modelo.propuesta == 1 else np.sqrt(v)
    np.testing.assert_array_equal(d.u, u)
    np.testing.assert_allclose(d.x, x, rtol=1e-12, atol=1e-12)
    if not (d.x.between(0, 1, inclusive="neither").all() and
            d.u.between(0, 1, inclusive="neither").all()):
        raise AssertionError("Valores fuera del intervalo abierto.")
    # Evaluación de la fórmula original, no de la simplificación del núcleo.
    r = (modelo.objetivo * d.x ** (modelo.objetivo-1)) / (
        modelo.m * modelo.propuesta * d.x ** (modelo.propuesta-1))
    np.testing.assert_allclose(d.probabilidad, r, rtol=1e-12, atol=1e-12)
    if not d.probabilidad.between(0, 1, inclusive="both").all():
        raise AssertionError("Probabilidad de aceptación inválida.")
    np.testing.assert_array_equal(d.aceptado, (d.u <= d.probabilidad).astype(int))


def diagnostico(d, modelo, n, semilla):
    a = int(d.aceptado.sum())
    p = modelo.eficiencia_teorica
    aceptados = d.loc[d.aceptado == 1, "x"].to_numpy()
    k = modelo.objetivo
    if a:
        ks = stats.kstest(aceptados, "beta", args=(k, 1))
        media, varianza, ks_d, ks_p = float(aceptados.mean()), float(aceptados.var()), float(ks.statistic), float(ks.pvalue)
    else:
        media = varianza = ks_d = ks_p = math.nan
    ancho = 1.96 * math.sqrt(p*(1-p)/n)
    return {
        "modelo": modelo.nombre, "n": n, "semilla": semilla, "m": modelo.m,
        "aceptados": a, "rechazados": n-a, "eficiencia_pct": 100*a/n,
        "eficiencia_teorica_pct": 100*p, "error_absoluto_pp": abs(100*a/n-100*p),
        "banda_95_inferior_pct": 100*max(0, p-ancho),
        "banda_95_superior_pct": 100*min(1, p+ancho),
        "media_aceptados": media, "media_teorica": k/(k+1),
        "varianza_aceptados": varianza,
        "varianza_teorica": k/((k+1)**2*(k+2)),
        "ks_d": ks_d, "ks_p": ks_p,
    }


def main(base: Path, semilla: int):
    resumen, comparacion = [], []
    for modelo in MODELOS:
        for n in TAMANOS:
            nombre = f"{modelo.nombre}_{n}.csv"
            p, j = [leer(base/l/nombre) for l in ("python", "java")]
            for d in (p, j):
                validar(d, modelo, n, semilla)
            for col in ("indice", "estado_x", "estado_u", "aceptado"):
                np.testing.assert_array_equal(p[col], j[col])
            np.testing.assert_allclose(p[NUMERICAS], j[NUMERICAS], atol=1e-12, rtol=1e-12)
            resumen.append(diagnostico(p, modelo, n, semilla))
            comparacion.append({"modelo": modelo.nombre, "n": n,
                                "max_diferencia_x": float(np.max(np.abs(p.x-j.x))),
                                "max_diferencia_u": float(np.max(np.abs(p.u-j.u))),
                                "max_diferencia_probabilidad": float(np.max(np.abs(p.probabilidad-j.probabilidad))),
                                "decisiones_distintas": int((p.aceptado != j.aceptado).sum()),
                                "estados_identicos": True})
            print(f"{modelo.nombre:21s} N={n:5d} · candidatos, estados y decisiones verificados")
    df = pd.DataFrame(resumen)
    df.to_csv(base/"resumen.csv", index=False, float_format="%.12g")
    docente = ["n", "aceptados", "rechazados", "eficiencia_pct", "eficiencia_teorica_pct", "error_absoluto_pp"]
    df.loc[df.modelo == "principal", docente].to_csv(base/"tabla_docente.csv", index=False, float_format="%.12g")
    pd.DataFrame(comparacion).to_csv(base/"comparacion_lenguajes.csv", index=False, float_format="%.12g")
    print("VALIDACIÓN CORRECTA: 9 escenarios, 48 000 candidatos por lenguaje.")
    print("Las bandas y KS son diagnósticos estadísticos, no criterios de aprobación determinista.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resultados", type=Path, required=True)
    parser.add_argument("--semilla", type=int, default=SEMILLA)
    args = parser.parse_args()
    main(args.resultados, args.semilla)
