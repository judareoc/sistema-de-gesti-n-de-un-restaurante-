from peewee import *

from .base_model import BaseModel
from .cliente_model import Cliente
from .mesa_model import Mesa
from .empleado_model import Empleado

class Pedido(BaseModel):

    cliente = ForeignKeyField(
        Cliente,
        backref='pedidos'
    )

    mesa = ForeignKeyField(
        Mesa,
        backref='pedidos'
    )

    empleado = ForeignKeyField(
        Empleado,
        backref='pedidos'
    )

    total = DecimalField()

    estado = CharField()

    es_reversion = IntegerField(
    default=0
)

    pedido_original_id = IntegerField(
        null=True
    )

    class Meta:
        table_name = 'pedidos'