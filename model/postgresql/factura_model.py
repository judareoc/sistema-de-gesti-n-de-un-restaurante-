from peewee import *

from .base_model import BaseModel
from .pedido_model import Pedido


class Factura(BaseModel):

    pedido = ForeignKeyField(
        Pedido,
        backref='facturas'
    )

    total = DecimalField()

    fecha = DateField()

    class Meta:
        table_name = 'facturas'