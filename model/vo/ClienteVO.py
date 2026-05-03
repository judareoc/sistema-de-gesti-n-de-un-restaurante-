from dataclasses import dataclass, field
from typing import Optional

@dataclass
class ClienteVO:
    id_cliente: int
    nombre: str
    apellido: Optional[str] = None
    telefono: Optional[str] = None
    email: Optional[str] = None
    fecha_registro: Optional[str] = None