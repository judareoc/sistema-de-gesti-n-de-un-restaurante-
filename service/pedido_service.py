from model.dao.custom.pedido_dao import PedidoDAO
from model.dao.custom.detalle_pedido_dao import DetallePedidoDAO
from model.vo.PedidoProductoVO import PedidoProductoVO
from model.dao.custom.facturaDao import FacturaDAO

class PedidoService:

    def __init__(self):
        self.pedido_dao = PedidoDAO()
        self.detalle_dao = DetallePedidoDAO()
        self.factura_dao = FacturaDAO()

    def crear_pedido(self, pedido_vo):
        # regla: estado inicial
        pedido_vo.estado = "pendiente"

        # guardar pedido
        pedido_id = self.pedido_dao.create(pedido_vo)

        return pedido_id

    def agregar_producto(self, pedido_id, producto_id, cantidad, precio):

        detalle = PedidoProductoVO(
            id_pedido=pedido_id,
            id_producto=producto_id,
            cantidad=cantidad,
            precio_unitario=precio,
        )

        self.detalle_dao.add_producto(detalle)

    def calcular_total(self, pedido_id):
        detalles = self.detalle_dao.get_by_pedido(pedido_id)

        total = sum(d.cantidad * d.precio_unitario for d in detalles)

        # guardar en BD
        self.pedido_dao.update_total(pedido_id, total)

        return total

    def cancelar_pedido(self, pedido_id):
        self.pedido_dao.update_estado(pedido_id, "cancelado")
        
    def generar_factura(self, pedido_id):
        total = self.calcular_total(pedido_id)

        factura_id = self.factura_dao.create(pedido_id, total)

        return factura_id