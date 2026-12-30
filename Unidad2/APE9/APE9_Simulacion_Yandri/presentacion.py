"""Presentación en consola de los resultados ya validados."""
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
import pandas as pd

console = Console()


def mostrar(resultados: Path, graficas: Path, semilla: int):
    datos = pd.read_csv(resultados/"resumen.csv")
    nombres = {"principal": "Principal", "complementario": "Complement.",
               "propuesta_mejorada": "Mejorada"}
    console.print(Panel(f"[bold]SIMULACIÓN · APE 9[/]\nAceptación-rechazo de Von Neumann"
                        f"\nYandri A. Piscocama J. · Semilla {semilla}", border_style="cyan"))
    tabla = Table(title="Resultados de Python y Java (decisiones idénticas)", header_style="bold cyan")
    for etiqueta in ("Modelo","N","Aceptados","Rechazados","E (%)","ET (%)","Error (pp)"):
        tabla.add_column(etiqueta, justify="left" if etiqueta=="Modelo" else "right")
    for r in datos.itertuples():
        sep = r.n == 10000
        tabla.add_row(nombres[r.modelo], str(r.n), str(r.aceptados), str(r.rechazados),
                      f"{r.eficiencia_pct:.2f}", f"{r.eficiencia_teorica_pct:.2f}",
                      f"{r.error_absoluto_pp:.2f}", end_section=sep)
    console.print(tabla)
    diag = Table(title="Diagnóstico de la distribución aceptada (N = 10 000)", header_style="bold cyan")
    for etiqueta in ("Modelo","Media","Teórica","Var.","Teórica","KS D","KS p"):
        diag.add_column(etiqueta, justify="left" if etiqueta=="Modelo" else "right")
    for r in datos[datos.n == 10000].itertuples():
        diag.add_row(nombres[r.modelo], f"{r.media_aceptados:.5f}", f"{r.media_teorica:.5f}",
                     f"{r.varianza_aceptados:.5f}", f"{r.varianza_teorica:.5f}",
                     f"{r.ks_d:.5f}", f"{r.ks_p:.4f}")
    console.print(diag)
    c = datos[(datos.modelo=="complementario") & (datos.n==10000)].iloc[0]
    m = datos[(datos.modelo=="propuesta_mejorada") & (datos.n==10000)].iloc[0]
    console.print(Panel(f"Objetivo fijo: 3x² | Propuesta 1 frente a 2x\n"
                        f"Eficiencia teórica: 33.33% → 66.67%\n"
                        f"Eficiencia experimental: {c.eficiencia_pct:.2f}% → {m.eficiencia_pct:.2f}%\n"
                        f"Ganancia experimental: {m.eficiencia_pct-c.eficiencia_pct:.2f} puntos porcentuales.",
                        title="Influencia de la propuesta", border_style="green"))
    console.print("KS y bandas de eficiencia son diagnósticos descriptivos; la validación determinista"
                  " verifica todas las decisiones, estados y recuentos.")
    console.print(f"[green]APE9 COMPLETADO CORRECTAMENTE[/] — CSV: {resultados.name}/ · gráficas: {graficas.name}/")
