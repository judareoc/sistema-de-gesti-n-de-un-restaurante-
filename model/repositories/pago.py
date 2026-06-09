

from model.postgresql.pago_model import Pago


class PagoRepository:

    def get_all(self):
        return Pago.select()

    def get_by_id(self, pago_id):
        return Pago.get_by_id(pago_id)

    def create(
        self,
        factura,
        monto,
        metodo,
        estado
    ):

        return Pago.create(
            factura=factura,
            monto=monto,
            metodo=metodo,
            estado=estado
        )

    def update(
        self,
        pago_id,
        datos
    ):

        return (
            Pago
            .update(**datos)
            .where(
                Pago.id == pago_id
            )
            .execute()
        )

    def delete(
        self,
        pago_id
    ):

        return (
            Pago
            .delete()
            .where(
                Pago.id == pago_id
            )
            .execute()
        )

    def pagos_aprobados(self):

        return (
            Pago
            .select()
            .where(
                Pago.estado == "APROBADO"
            )
        )

    def pagos_pendientes(self):

        return (
            Pago
            .select()
            .where(
                Pago.estado == "PENDIENTE"
            )
        )