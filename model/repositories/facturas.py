from model.postgresql.factura_model import Factura


class FacturaRepository:

    def get_all(self):
        return Factura.select()

    def get_by_id(self, factura_id):
        return Factura.get_by_id(factura_id)

    def create(
        self,
        pedido,
        total,
        fecha
    ):

        return Factura.create(
            pedido=pedido,
            total=total,
            fecha=fecha
        )

    def update(
        self,
        factura_id,
        datos
    ):

        return (
            Factura
            .update(**datos)
            .where(
                Factura.id == factura_id
            )
            .execute()
        )

    def delete(
        self,
        factura_id
    ):

        return (
            Factura
            .delete()
            .where(
                Factura.id == factura_id
            )
            .execute()
        )