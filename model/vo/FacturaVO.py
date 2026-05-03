from dataclasses import dataclass

@dataclass
class FacturaVO:
    id_factura: int
    id_pedido: int
    fecha_emision: str
    subtotal: float
    impuesto: float
    total: float