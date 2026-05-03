from dataclasses import dataclass

@dataclass
class MesaVO:
    id_mesa: int
    numero_mesa: int
    capacidad: int
    ubicacion: str
    estado: str