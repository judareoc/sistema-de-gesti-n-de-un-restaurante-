from dataclasses import dataclass

@dataclass(frozen=True)
class PedidoProductoVO:
    id_pedido: int
    id_producto: int
    cantidad: int
    precio_unitario: float
    