from dataclasses import dataclass

@dataclass(frozen=True)
class CargoVO:
    id_cargo: int
    nombre_cargo: str
    descripcion: str