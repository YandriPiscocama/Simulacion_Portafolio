# Arquitectura modular del APE 9

| Capa | Python | Java | Responsabilidad |
|---|---|---|---|
| Núcleo | python/aceptacion_core.py | java/AceptacionCore.java | LCG, modelos de densidad, propuesta y criterio de aceptación, sin E/S |
| Aplicación | python/main.py | java/Main.java | Nueve experimentos; exportación de candidatos |
| Infraestructura | ejecutar_experimentos.py, presentacion.py, graficar_resultados.py | Compilación temporal con javac | Automatización, tablas, validación y visualización |
| Verificación | tests/test_aceptacion.py, tests/validar_resultados.py | java/TestAceptacion.java | Pruebas deterministas y comparación completa de las muestras |

## Modelo matemático

Para Beta(k,1) y Beta(l,1) con enteros k >= l >= 1 y soporte [0,1]:

- f(x) = k x^(k-1); g(x) = l x^(l-1).
- M = k/l, pues f(x)/g(x) = (k/l) x^(k-l) alcanza su máximo en x = 1.
- Generar V, U uniformes; X = V^(1/l) tiene densidad g.
- Aceptar X si U <= f(X)/(M g(X)) = X^(k-l).
- Eficiencia teórica = 1/M.
- Media objetivo = k/(k+1); varianza objetivo = k/((k+1)^2 (k+2)).

La simplificación de R evita dividir entre cero en el extremo del soporte. Solo se generan candidatos en (0,1). El validador calcula la fórmula original para contrastarla con R.

El generador de 32 bits usa a = 1664525, c = 1013904223, m = 2^32; U = (estado+0,5)/m. Python y Java emplean dos estados consecutivos por candidato. Se comparten secuencias para comparar los métodos; no se afirma que sean muestras independientes entre escenarios.

## Flujo

1. Pruebas Python y Java.
2. Compilación Java en una carpeta temporal.
3. Experimentos en ambos lenguajes con la misma semilla.
4. Validación de todos los estados y criterios; evaluación estadística.
5. Exportación de tablas y cuatro figuras.
6. Presentación de resultados en consola.

El núcleo es independiente de Pandas, SciPy, Matplotlib y Rich. Las dependencias externas se usan para el análisis, gráficas y presentación.
