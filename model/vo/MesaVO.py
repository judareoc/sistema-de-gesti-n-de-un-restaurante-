from dataclasses import dataclass
from typing import Optional

@dataclass
class MesaVO:
    id_mesa: int
    numero_mesa: int
    capacidad: int
    ubicacion: Optional[str] = None
    estado: str = "disponible"