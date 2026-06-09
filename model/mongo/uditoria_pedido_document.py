from mongoengine import *

class AuditoriaPedido(Document):

    pedido_id = IntField(required=True)

    accion = StringField(required=True)

    usuario = StringField(required=True)

    fecha = DateTimeField(required=True)

    meta = {
        "collection": "auditoria_pedidos"
    }