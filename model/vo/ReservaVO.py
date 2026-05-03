from dataclasses import dataclass, field
from typing import Optional, Callable


#lazy laoding

@dataclass
class ReservaVO:
    id_reserva: int
    id_cliente: int
    id_mesa: int
    fecha_hora: str
    numero_personas: int
    estado: str
    observaciones: str

    _cliente_loader: Optional[Callable] = field(default=None, repr=False)
    _cliente_cache = field(default=None, repr=False)

    @property
    def cliente(self):
        if self._cliente_cache is None and self._cliente_loader:
            self._cliente_cache = self._cliente_loader()
        return self._cliente_cache