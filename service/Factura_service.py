from model.dao.custom.facturaDao import FacturaDAO


class FacturaService:

    def __init__(self):
        self.dao = FacturaDAO()

    def crear_factura(self, pedido_id, total):
        return self.dao.create(pedido_id, total)

    def obtener_factura(self, factura_id):
        return self.dao.get_by_id(factura_id)

    def listar_facturas(self):
        return self.dao.get_all()

    def actualizar_factura(self, factura_id, total):
        self.dao.update(factura_id, total)

    def eliminar_factura(self, factura_id):
        self.dao.delete(factura_id)