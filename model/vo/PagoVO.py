from dataclasses import dataclass

@dataclass
class PagoVO:
    id_pago: int
    id_factura: int
    metodo_pago: str
    monto: float
    fecha_pago: str