from dataclasses import dataclass

@dataclass
class Tela:
    id: int
    nombre: str
    precio_por_metro: float
    moneda: str
    disponibilidad: bool

@dataclass
class ServicioCostura:
    id: int
    nombre: str
    descripcion: str
    precio_base: float
    tiempo_estimado: str