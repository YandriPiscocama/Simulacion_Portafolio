"""Genera curvas e histogramas de los nueve escenarios y compara eficiencias."""
import argparse
from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent / "python"))
from aceptacion_core import MODELOS, TAMANOS

NOMBRES = {
    "principal": "Principal: f(x) = 2x, g(x) = 1",
    "complementario": "Complementario: f(x) = 3x², g(x) = 1",
    "propuesta_mejorada": "Comparativo: f(x) = 3x², g(x) = 2x",
}


def graficar(resultados: Path, salida: Path):
    salida.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False,
                         "axes.spines.right": False, "figure.facecolor": "#ffffff"})
    colores = ("#16794f", "#b45431")
    rejilla = np.linspace(0, 1, 300)
    for modelo in MODELOS:
        fig, axs = plt.subplots(3, 2, figsize=(11, 11), layout="constrained")
        fig.suptitle(NOMBRES[modelo.nombre], fontsize=16, fontweight="bold")
        for fila, n in enumerate(TAMANOS):
            d = pd.read_csv(resultados/"python"/f"{modelo.nombre}_{n}.csv")
            acep = d.aceptado == 1
            a = int(acep.sum())
            ax, hist = axs[fila]
            ax.scatter(d.loc[~acep, "x"], d.loc[~acep, "u"], s=7,
                       alpha=.32, color=colores[1], label=f"Rechazados: {n-a:,}".replace(",", " "))
            ax.scatter(d.loc[acep, "x"], d.loc[acep, "u"], s=7,
                       alpha=.32, color=colores[0], label=f"Aceptados: {a:,}".replace(",", " "))
            ax.plot(rejilla, [modelo.probabilidad(t) for t in rejilla],
                    color="#15283d", lw=2, label="Umbral R(x)")
            ax.set(xlim=(0, 1), ylim=(0, 1), xlabel="Candidato X", ylabel="Uniforme U",
                   title=f"N = {n:,} · aceptación: {100*a/n:.2f}%".replace(",", " "))
            ax.legend(loc="upper left", frameon=True, framealpha=0.96, facecolor="white", edgecolor="none", fontsize=8)
            valores = d.loc[acep, "x"]
            if len(valores):
                hist.hist(valores, bins=20, range=(0,1), density=True, color="#467fbe",
                          edgecolor="white", alpha=.7, label="Aceptados (densidad)")
            hist.plot(rejilla, [modelo.f(t) for t in rejilla],
                      color="#192c46", lw=2, label="Objetivo f(x)")
            hist.plot(rejilla, [modelo.g(t) for t in rejilla],
                      color="#b45431", lw=1.5, ls="--", label="Propuesta g(x)")
            hist.set(xlim=(0, 1), xlabel="X", ylabel="Densidad", title=f"Distribución · {a:,} aceptados".replace(",", " "))
            hist.legend(loc="upper left", frameon=False, fontsize=8)
        fig.savefig(salida/f"{modelo.nombre}.png", dpi=145)
        plt.close(fig)
    resumen = pd.read_csv(resultados/"resumen.csv")
    fig, axs = plt.subplots(1,3, figsize=(12,4.4), sharey=True, layout="constrained")
    fig.suptitle("Eficiencia experimental y teórica por modelo", fontsize=15, fontweight="bold")
    for ax, modelo in zip(axs, MODELOS):
        d = resumen[resumen.modelo == modelo.nombre].sort_values("n")
        xx = np.arange(len(d))
        ax.fill_between(xx, d.banda_95_inferior_pct.to_numpy(), d.banda_95_superior_pct.to_numpy(),
                        color="#dbe5ef", label="Banda teórica aprox. 95%")
        ax.axhline(modelo.eficiencia_teorica*100, color="#474e55", lw=1.7, ls="--", label="Teórica")
        ax.plot(xx, d.eficiencia_pct, "o-", color="#2563a5", lw=2, label="Experimental")
        for i, row in enumerate(d.itertuples()):
            ax.annotate(f"{row.eficiencia_pct:.2f}%", (i, row.eficiencia_pct),
                        xytext=(0,8), textcoords="offset points", ha="center", fontsize=9)
        ax.set(xticks=xx, xticklabels=["1 000","5 000","10 000"], ylim=(20,77), xlabel="Candidatos")
        ax.set_title({"principal":"Principal", "complementario":"Complementario",
                      "propuesta_mejorada":"Propuesta mejorada"}[modelo.nombre])
        ax.grid(axis="y", alpha=.2)
        ax.legend(loc="lower right", fontsize=7, frameon=False)
    axs[0].set_ylabel("Eficiencia (%)")
    fig.savefig(salida/"eficiencias.png", dpi=155)
    plt.close(fig)
    print("Cuatro figuras generadas (9 escenarios y comparación de eficiencia).")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--resultados", type=Path, required=True)
    p.add_argument("--salida", type=Path, required=True)
    a = p.parse_args()
    graficar(a.resultados, a.salida)
