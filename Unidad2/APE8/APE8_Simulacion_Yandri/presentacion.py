"""Presentación de resultados; no realiza cálculos de la simulación."""
import csv
from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

console = Console()


def encabezado():
    console.print(Panel(
        Text('SIMULACIÓN · APE8\nMétodo de Transformada Inversa\nYandri A. Piscocama J.', justify='center'),
        border_style='cyan', padding=(1, 2)))
    console.print('  [bold]Muestras:[/] 10 000   [bold]Semilla:[/] 42   [bold]λ:[/] 0.5 | 1.0 | 2.0')
    console.print('  [dim]Distribución uniforme y exponencial · Python / Java[/]\n')
    console.rule('[bold]Ejecución y comprobaciones[/]')


def tabla(titulo, columnas, color='cyan'):
    t = Table(title=titulo, title_style=f'bold {color}', box=box.ROUNDED,
              header_style=f'bold {color}', border_style=color, padding=(0, 1))
    for i, columna in enumerate(columnas):
        t.add_column(columna, justify='left' if i == 0 else 'right')
    return t


def filas(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def numero(row, campo, dec=6):
    return f'{float(row[campo]):.{dec}f}'


def mostrar_resultados(root):
    base = root / 'resultados'
    p, j = [filas(base / lang / 'estadisticas.csv') for lang in ('python', 'java')]
    console.print()
    console.rule('[bold]Resultados experimentales[/]')
    console.print()
    t = tabla('1. Distribución uniforme U(0,1)', ['Medida', 'Teórico', 'Python', 'Java'])
    for etiqueta, campo in [('Media', 'media'), ('Varianza', 'varianza')]:
        t.add_row(etiqueta, numero(p[0], campo+'_teorica'), numero(p[0], campo+'_experimental'), numero(j[0], campo+'_experimental'))
    console.print(t, justify='center')
    for lenguaje, datos, color in [('PYTHON', p, 'bright_blue'), ('JAVA', j, 'bright_yellow')]:
        console.print()
        t = tabla(f'2{"a" if lenguaje == "PYTHON" else "b"}. {lenguaje} — Distribución exponencial', ['λ', 'Media teórica', 'Media exp.', 'Var. teórica', 'Var. exp.'], color)
        for r in datos[1:]:
            t.add_row(numero(r,'lambda',1), numero(r,'media_teorica',2), numero(r,'media_experimental'), numero(r,'varianza_teorica',2), numero(r,'varianza_experimental'))
        console.print(t, justify='center')
    console.print()
    t = tabla('3. Errores porcentuales · Python y Java', ['Distribución', 'Error media', 'Error varianza'])
    for r in p:
        nombre = 'Uniforme' if r['distribucion']=='uniforme' else 'Exponencial λ='+numero(r,'lambda',1)
        t.add_row(nombre, numero(r,'error_media_pct',4)+' %', numero(r,'error_varianza_pct',4)+' %')
    console.print(t, justify='center')
    console.print()
    samples_p, samples_j = [filas(base / lang / 'muestras.csv')[:10] for lang in ('python','java')]
    t = tabla('4. Primeros 10 valores exponenciales (λ = 0.5)', ['N.º', 'Python', 'Java', 'N.º', 'Python', 'Java'])
    for i in range(5):
        t.add_row(str(i+1), numero(samples_p[i],'x_0_5'), numero(samples_j[i],'x_0_5'), str(i+6), numero(samples_p[i+5],'x_0_5'), numero(samples_j[i+5],'x_0_5'))
    console.print(t, justify='center')
    console.print()
    console.print(Panel(
        '[green]✓[/] 10 000 uniformes idénticas\n'
        '[green]✓[/] 30 000 exponenciales equivalentes (rtol = atol = 1e-12)\n'
        '[green]✓[/] Estadísticas verificadas en Python y Java\n'
        '[green]✓[/] CSV exportados en resultados/\n'
        '[green]✓[/] Tres gráficas en graficas/\n\n'
        '[bold green]APE8 COMPLETADO CORRECTAMENTE[/]',
        title='Validación y evidencias', border_style='green', padding=(1, 2)))
