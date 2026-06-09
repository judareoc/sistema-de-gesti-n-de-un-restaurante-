from base_model import db

from cliente_model import Cliente
from empleado_model import Empleado
from mesa_model import Mesa
from producto_model import Producto
from pedido_model import Pedido
from detalle_pedido_model import DetallePedido
from factura_model import Factura
from pago_model import Pago
from reserva_model import Reserva

db.connect()

db.create_tables([
    Cliente,
    Empleado,
    Mesa,
    Producto,
    Pedido,
    DetallePedido,
    Factura,
    Pago,
    Reserva
])

print("Tablas creadas correctamente")