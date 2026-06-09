from peewee import *

from .base_model import BaseModel
from .pedido_model import Pedido
from .producto_model import Producto

class DetallePedido(BaseModel):

    pedido = ForeignKeyField(
        Pedido,
        backref='detalles'
    )

    producto = ForeignKeyField(
        Producto,
        backref='detalles'
    )

    cantidad = IntegerField()

    subtotal = DecimalField()

    class Meta:
        table_name = 'detalle_pedido'