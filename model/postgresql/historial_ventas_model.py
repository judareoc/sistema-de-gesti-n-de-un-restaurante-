from peewee import *

from .base_model import BaseModel


class HistorialPago(BaseModel):

    pago_id = IntegerField()

    factura_id = IntegerField()

    monto = DecimalField()

    metodo = CharField()

    estado = CharField()

    fecha = DateTimeField()

    class Meta:
        table_name = "historial_pagos"