from dataclasses import dataclass

@dataclass(frozen=True)
class ProductoIngredienteVO:
    id_producto: int
    id_ingrediente: int
    cantidad: float