from model.postgresql.historial_ventas_model import HistorialPago



class HistorialPagoRepository:

    def get_all(self):
        return HistorialPago.select()

    def get_by_id(self, historial_id):
        return HistorialPago.get_by_id(historial_id)

    def create(
        self,
        pago_id,
        factura_id,
        monto,
        metodo,
        estado,
        fecha
    ):

        return HistorialPago.create(
            pago_id=pago_id,
            factura_id=factura_id,
            monto=monto,
            metodo=metodo,
            estado=estado,
            fecha=fecha
        )

    def delete(
        self,
        historial_id
    ):

        return (
            HistorialPago
            .delete()
            .where(
                HistorialPago.id == historial_id
            )
            .execute()
        )