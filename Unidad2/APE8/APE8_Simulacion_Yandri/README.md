# APE 8 — Transformada Inversa

**Asignatura:** Simulación · Quinto ciclo · Universidad Nacional de Loja  
**Estudiante:** Yandri A. Piscocama J.

Implementación del método de Transformada Inversa en Python y Java. Se generan 10 000 variables uniformes con un LCG de semilla 42 y se obtienen 10 000 variables exponenciales para cada tasa (λ = 0,5; 1,0 y 2,0).

## Requisitos

- Python 3.10 o superior (con pip y venv).
- JDK 17 o superior, con los comandos `java` y `javac` disponibles en PATH.
- Git, si se desea clonar el repositorio.
- Dependencias de Python declaradas en `requirements.txt`: NumPy, Pandas, Matplotlib y Rich.

## Ejecutar en Windows (PowerShell)

Desde la raíz del repositorio `Simulacion_Portafolio`, abre PowerShell y ejecuta:

```powershell
cd Unidad2/APE8/APE8_Simulacion_Yandri
python --version
java -version
javac -version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe ejecutar_experimentos.py
```

Si el comando `python` no está disponible pero se dispone del lanzador de Windows, usa `py -3` en los comandos iniciales de versión y creación del entorno. Los comandos posteriores usan directamente el Python del entorno virtual; no es necesario activar scripts de PowerShell.

## Ejecutar en Linux (Ubuntu)

Desde la raíz del repositorio `Simulacion_Portafolio`, abre una terminal y ejecuta:

```bash
cd Unidad2/APE8/APE8_Simulacion_Yandri
python3 --version
java -version
javac -version
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python ejecutar_experimentos.py
```

Si Ubuntu no tiene el módulo para crear entornos virtuales o el JDK, instala los paquetes correspondientes, por ejemplo:

```bash
sudo apt install python3-venv default-jdk
```

Comprueba que la versión del JDK sea 17 o superior.

> Si descargaste solo esta carpeta, abre la terminal directamente en el directorio que contiene `requirements.txt` y omite el comando `cd` inicial.

## Resultados

El ejecutor realiza las pruebas unitarias, compila Java en una carpeta temporal, ejecuta las implementaciones de Python y Java, verifica la equivalencia numérica de las muestras y genera tres gráficas. Al finalizar, presenta las tablas estadísticas en consola.

- `resultados/python/` y `resultados/java/`: muestras y estadísticas.
- `resultados/tabla_docente.csv`: medias y varianzas teóricas y experimentales.
- `resultados/errores_porcentuales.csv`: comparación con los valores teóricos.
- `resultados/comparacion_lenguajes.csv`: diferencias máximas entre ambos lenguajes.
- `graficas/`: distribución uniforme, distribución exponencial y comparación de tasas.

Los resultados y gráficas incluidos se pueden reproducir al volver a ejecutar el programa; los archivos de salida se sobrescriben.

## Pruebas

La ejecución principal incluye cuatro pruebas unitarias y una validación cruzada de resultados. Para mostrar también la salida original de los procesos, ejecuta el mismo comando con la opción `--detallado`.

## Arquitectura y método

Consulta [ARQUITECTURA.md](ARQUITECTURA.md) para conocer la estructura modular en tres capas.

El LCG de 32 bits utiliza a = 1664525, c = 1013904223 y m = 2³². La normalización U = (estado + 0,5)/m garantiza 0 < U < 1. Se reutiliza la misma muestra uniforme para las tres tasas y se aplica X = -log1p(-U)/λ. Para la varianza experimental se utiliza el divisor N.

La validación numérica confirma la equivalencia de las implementaciones, no constituye por sí sola una prueba de independencia o de bondad de ajuste.

## Informe

[Informe individual del APE 8 (PDF)](../APE8_Piscocama_Yandri.pdf)

Código y documentación inicial elaborados con apoyo de ChatGPT; el estudiante debe ejecutar, revisar e interpretar los resultados.
