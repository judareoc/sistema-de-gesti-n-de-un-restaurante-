from dataclasses import dataclass

@dataclass
class PedidoVO:
    id_pedido: int
    id_cliente: int
    id_mesa: int
    total: float
    estado: str
    es_reversion: int = 0
    pedido_original_id: int = None