from peewee import *

from .base_model import BaseModel
from .factura_model import Factura


class Pago(BaseModel):

    factura = ForeignKeyField(
        Factura,
        backref='pagos'
    )

    monto = DecimalField()

    metodo = CharField()

    estado = CharField()

    class Meta:
        table_name = 'pagos'