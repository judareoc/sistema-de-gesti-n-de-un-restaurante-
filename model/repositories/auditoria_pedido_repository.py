from model.mongo.auditoria_pedido_document import (
    AuditoriaPedido
)


class AuditoriaPedidoRepository:

    def get_all(self):

        return AuditoriaPedido.objects()

    def get_by_id(
        self,
        auditoria_id
    ):

        return AuditoriaPedido.objects(
            id=auditoria_id
        ).first()

    def create(
        self,
        pedido_id,
        accion,
        usuario,
        fecha
    ):

        auditoria = AuditoriaPedido(
            pedido_id=pedido_id,
            accion=accion,
            usuario=usuario,
            fecha=fecha
        )

        auditoria.save()

        return auditoria

    def delete(
        self,
        auditoria_id
    ):

        auditoria = self.get_by_id(
            auditoria_id
        )

        if auditoria:

            auditoria.delete()

            return True

        return False

    def count(self):

        return AuditoriaPedido.objects.count()