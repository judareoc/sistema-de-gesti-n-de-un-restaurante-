from dataclasses import dataclass

@dataclass
class ProductoVO:
    id_producto: int
    id_categoria: int
    nombre: str
    descripcion: str
    precio: float
    disponible: bool
    tiempo_prep: int