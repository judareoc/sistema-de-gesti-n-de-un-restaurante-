from dataclasses import dataclass

@dataclass(frozen=True)
class CategoriaVO:
    id_categoria: int
    nombre: str
    descripcion: str
    imagen_url: str