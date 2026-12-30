"""Núcleo del APE9: generador y aceptación-rechazo para densidades k*x^(k-1)."""
from dataclasses import dataclass
import math
from typing import Iterator

A = 1664525
C = 1013904223
MODULO = 2**32
SEMILLA = 42
TAMANOS = (1000, 5000, 10000)


class LCG:
    """Generador congruencial de 32 bits, normalizado en el intervalo abierto."""

    def __init__(self, semilla: int = SEMILLA):
        if not isinstance(semilla, int) or not 0 <= semilla < MODULO:
            raise ValueError("La semilla debe ser un entero entre 0 y 2^32-1.")
        self.estado = semilla

    def uniforme(self) -> tuple[int, float]:
        self.estado = (A * self.estado + C) % MODULO
        return self.estado, (self.estado + 0.5) / MODULO


@dataclass(frozen=True)
class Modelo:
    """Objetivo Beta(k,1), propuesta Beta(l,1), con k >= l > 0."""

    nombre: str
    objetivo: int
    propuesta: int

    def __post_init__(self):
        if not (isinstance(self.objetivo, int) and isinstance(self.propuesta, int)
                and self.objetivo >= self.propuesta >= 1):
            raise ValueError("Se requiere objetivo >= propuesta >= 1.")

    @property
    def m(self) -> float:
        return self.objetivo / self.propuesta

    @property
    def eficiencia_teorica(self) -> float:
        return 1.0 / self.m

    def f(self, x: float) -> float:
        return self.objetivo * x ** (self.objetivo - 1) if 0 <= x <= 1 else 0.0

    def g(self, x: float) -> float:
        return self.propuesta * x ** (self.propuesta - 1) if 0 <= x <= 1 else 0.0

    def candidato(self, v: float) -> float:
        if not 0 < v < 1:
            raise ValueError("La uniforme base debe pertenecer a (0,1).")
        if self.propuesta == 1:
            return v
        if self.propuesta == 2:
            return math.sqrt(v)
        return v ** (1 / self.propuesta)

    def probabilidad(self, x: float) -> float:
        if not 0 <= x <= 1:
            raise ValueError("Candidato fuera del soporte [0,1].")
        # R = f/(M*g) = x^(k-l). La simplificación evita dividir 0/0 en x=0.
        exponente = self.objetivo - self.propuesta
        if exponente == 0:
            return 1.0
        if exponente == 1:
            return x
        if exponente == 2:
            return x * x
        return x ** exponente

    def aceptar(self, x: float, u: float) -> bool:
        if not 0 <= u <= 1:
            raise ValueError("U debe pertenecer a [0,1].")
        return u <= self.probabilidad(x)


MODELOS = (
    Modelo("principal", 2, 1),
    Modelo("complementario", 3, 1),
    Modelo("propuesta_mejorada", 3, 2),
)


@dataclass(frozen=True)
class Candidato:
    indice: int
    estado_x: int
    estado_u: int
    x: float
    u: float
    probabilidad: float
    aceptado: bool


def simular(modelo: Modelo, n: int, semilla: int = SEMILLA) -> Iterator[Candidato]:
    """Genera exactamente n candidatos; cada candidato consume dos uniformes."""
    if not isinstance(n, int) or n <= 0:
        raise ValueError("N debe ser un entero positivo.")
    rng = LCG(semilla)
    for i in range(1, n + 1):
        estado_x, v = rng.uniforme()
        estado_u, u = rng.uniforme()
        x = modelo.candidato(v)
        r = modelo.probabilidad(x)
        yield Candidato(i, estado_x, estado_u, x, u, r, modelo.aceptar(x, u))
