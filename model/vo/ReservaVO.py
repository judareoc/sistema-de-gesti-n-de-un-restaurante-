from dataclasses import dataclass
from typing import Optional


@dataclass
class ReservaVO:

    id_reserva: Optional[int] = None
    id_cliente: int = 0
    id_mesa: int = 0
    fecha: str = ""
    estado: str = "pendiente"