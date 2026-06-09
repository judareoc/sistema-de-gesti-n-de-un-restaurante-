from model.mongo.historial_pago_document import HistorialPago


class HistorialPagoMongoRepository:

    def get_all(self):

        return HistorialPago.objects()

    def create(
        self,
        pago_id,
        factura_id,
        monto,
        metodo,
        estado,
        fecha
    ):

        historial = HistorialPago(
            pago_id=pago_id,
            factura_id=factura_id,
            monto=monto,
            metodo=metodo,
            estado=estado,
            fecha=fecha
        )

        historial.save()

        return historial