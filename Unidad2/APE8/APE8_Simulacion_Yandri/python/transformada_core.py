"""Núcleo matemático puro: sin archivos ni gráficas."""
import math

A, C, M = 1664525, 1013904223, 2**32


def generar_uniformes(n, semilla=42):
    if n <= 0:
        raise ValueError('N debe ser positivo')
    estado = semilla % M
    muestra = []
    for _ in range(n):
        estado = (A * estado + C) % M
        # Desplazamiento de media unidad: garantiza 0 < U < 1.
        muestra.append((estado + 0.5) / M)
    return muestra


def transformada_inversa(u, tasa):
    if not math.isfinite(tasa) or tasa <= 0:
        raise ValueError('lambda debe ser finito y positivo')
    if not 0 < u < 1:
        raise ValueError('U debe pertenecer a (0,1)')
    return -math.log1p(-u) / tasa


def calcular_media(datos):
    return sum(datos) / len(datos)


def calcular_varianza(datos):
    media = calcular_media(datos)
    return sum((x - media)**2 for x in datos) / len(datos)


def error_porcentual(experimental, teorico):
    return abs(experimental - teorico) / abs(teorico) * 100
