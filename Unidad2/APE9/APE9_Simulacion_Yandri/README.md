# APE 9 — Método de aceptación-rechazo de Von Neumann

**Asignatura:** Simulación · Quinto ciclo · Universidad Nacional de Loja
**Estudiante:** Yandri A. Piscocama J.

Generación de variables aleatorias mediante aceptación-rechazo. Implementación equivalente en Python y Java.

## Requisitos

- Python 3.10 o superior (pip y venv disponibles).
- JDK 17 o superior, con los comandos `java` y `javac` en PATH.
- Dependencias indicadas en `requirements.txt`: NumPy, Pandas, Matplotlib, SciPy y Rich.

## Ejecutar en Windows (PowerShell)

Desde la raíz del repositorio:

```powershell
cd Unidad2/APE9/APE9_Simulacion_Yandri
python --version
java -version
javac -version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe ejecutar_experimentos.py
```

Si `python` no está disponible y tienes el lanzador de Windows, usa `py -3` para verificar la versión y crear el entorno. No necesitas activar el entorno ni modificar la política de ejecución de PowerShell.

## Ejecutar en Linux (Ubuntu)

Desde la raíz del repositorio:

```bash
cd Unidad2/APE9/APE9_Simulacion_Yandri
python3 --version
java -version
javac -version
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python ejecutar_experimentos.py
```

Si falta el módulo venv o el JDK, en Ubuntu puedes instalar `python3-venv` y `default-jdk` con el gestor de paquetes, verificando que el JDK sea 17 o superior.

Si descargaste el proyecto sin clonar el repositorio, entra directamente en la carpeta que contiene `requirements.txt` y omite el comando `cd` anterior.

Opciones del ejecutor: `--detallado` muestra la salida de cada etapa; `--semilla 123` permite reproducir el experimento con otra semilla válida de 32 bits. Por defecto se usa 42. Las salidas de esa ejecución sobrescriben las anteriores.

## Experimentos

Cada modelo se ejecuta con 1 000, 5 000 y 10 000 **candidatos** (no valores aceptados). Cada candidato consume dos uniformes consecutivas del LCG y se registra tanto si es aceptado como si es rechazado.

| Modelo | Objetivo f(x) | Propuesta g(x) | M | Criterio | Eficiencia teórica |
|---|---|---|---:|---|---:|
| Principal | 2x | 1 | 2 | U ≤ X | 50 % |
| Complementario | 3x² | 1 | 3 | U ≤ X² | 33,33 % |
| Propuesta mejorada | 3x² | 2x | 1,5 | U ≤ X | 66,67 % |

El tercer modelo compara dos propuestas para el mismo objetivo 3x². Para muestrear la propuesta 2x se usa X = sqrt(V), donde V es uniforme.

Se reinicia el LCG con la misma semilla en cada escenario. Los tamaños son prefijos de una secuencia común; no se consideran repeticiones independientes. Esta decisión facilita la comparación controlada entre modelos y lenguajes.

## Resultados y gráficas

- `resultados/python/` y `resultados/java/`: nueve archivos CSV por lenguaje con índice, estados LCG, X, U, probabilidad de aceptación y decisión (1 aceptado, 0 rechazado).
- `resultados/tabla_docente.csv`: los tres casos principales requeridos por la guía.
- `resultados/resumen.csv`: nueve escenarios, eficiencia teórica y experimental, errores en puntos porcentuales, medias, varianzas y diagnóstico KS.
- `resultados/comparacion_lenguajes.csv`: diferencias máximas y número de decisiones distintas.
- `graficas/`: tres figuras con diagramas de dispersión, curvas e histogramas de los nueve casos; una figura comparativa de eficiencias.

Las gráficas se calculan a partir de los CSV de Python después de verificar la equivalencia con Java. Los histogramas son de densidad de los candidatos aceptados; las curvas representan las densidades teóricas objetivo y propuesta.

## Validación

El ejecutor realiza ocho pruebas unitarias de Python, pruebas deterministas de Java, compilación temporal y validación de los 48 000 candidatos de cada implementación. Verifica los estados, el criterio de aceptación, las cuentas y la equivalencia numérica. Las bandas aproximadas del 95 % y KS son diagnósticos bajo el supuesto ideal de uniformes independientes; no son una prueba de independencia del LCG ni condiciones obligatorias para aprobar una ejecución.

Consulte [ARQUITECTURA.md](ARQUITECTURA.md) para conocer los módulos y reglas matemáticas.

Código y documentación inicial realizados con apoyo de ChatGPT. El estudiante debe revisar, ejecutar e interpretar los resultados.
