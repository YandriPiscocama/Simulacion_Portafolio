# Arquitectura modular en tres capas (Layered Architecture)

| Capa | Archivos | Responsabilidad |
|---|---|---|
| Núcleo | python/transformada_core.py, java/TransformadaCore.java | LCG, transformada inversa, media, varianza, error porcentual. Sin E/S. |
| Aplicación | python/main.py, java/Main.java | Organizar la muestra, aplicar las tres tasas y presentar estadísticas. |
| Infraestructura | ejecutar_experimentos.py, ejecutar_experimentos.ps1, graficar_resultados.py, presentacion.py, CSV | Automatizar, almacenar, visualizar y presentar las tablas de consola. Los ejecutables incluyen la escritura CSV para mantener una estructura pequeña. |

## Flujo

```text
PowerShell (opcional) / Python ejecutor
  ├─ pruebas unitarias
  ├─ compilar Java
  ├─ Python main -> núcleo Python -> CSV Python
  ├─ Java Main   -> núcleo Java   -> CSV Java
  ├─ validar_resultados.py -> comparación y tabla docente
  └─ graficar_resultados.py -> tres imágenes PNG
```

En cada núcleo: semilla 42 -> LCG -> 10 000 U en (0,1) -> misma muestra U para lambda 0.5, 1 y 2 -> medias, varianzas y errores.

La dependencia matemática va desde los ejecutables hacia el núcleo, no al revés. No se introducen interfaces, servicios ni frameworks adicionales. Es una separación ligera de responsabilidades, no una arquitectura hexagonal estricta.

`presentacion.py` lee los CSV validados y construye la interfaz de terminal con Rich. No modifica las muestras ni realiza cálculos matemáticos.
