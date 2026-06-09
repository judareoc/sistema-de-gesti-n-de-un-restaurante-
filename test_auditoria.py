from datetime import datetime
from db.mongo_connection import *
from model.mongo.uditoria_pedido_document import AuditoriaPedido

auditoria = AuditoriaPedido(
    pedido_id=1,
    accion="PEDIDO ACTUALIZADO",
    usuario="Administrador",
    fecha=datetime.now()
)

auditoria.save()

print("Auditoría guardada")