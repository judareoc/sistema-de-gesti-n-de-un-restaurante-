from mongoengine import *

class HistorialPago(Document):

    pago_id = IntField(required=True)

    factura_id = IntField(required=True)

    monto = FloatField(required=True)

    metodo = StringField(required=True)

    estado = StringField(required=True)

    fecha = DateTimeField(required=True)

    meta = {
        "collection": "historial_pagos"
    }