from dataclasses import dataclass

@dataclass
class IngredienteVO:
    id_ingrediente: int
    nombre: str
    cantidad_stock: float
    unidad_medida: str
    stock_minimo: float
    fecha_actualizacion: str