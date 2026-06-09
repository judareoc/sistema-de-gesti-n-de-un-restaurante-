from model.dao.custom.pedido_dao import PedidoDAO
from model.dao.custom.detalle_pedido_dao import DetallePedidoDAO
from model.dao.custom.facturaDao import FacturaDAO
from model.dao.custom.pagoDao import PagoDAO
from model.dao.custom.historial_dao import HistorialDAO

from model.vo.PedidoProductoVO import PedidoProductoVO


class PedidoService:

    def __init__(self):
        self.pedido_dao = PedidoDAO()
        self.detalle_dao = DetallePedidoDAO()
        self.factura_dao = FacturaDAO()
        self.pago_dao = PagoDAO()
        self.historial_dao = HistorialDAO()

    # ==========================
    # CRUD PEDIDO
    # ==========================

    def crear_pedido(self, pedido_vo):

        pedido_vo.estado = "pendiente"

        pedido_id = self.pedido_dao.create(pedido_vo)

        return pedido_id

    def obtener_pedido(self, pedido_id):
        return self.pedido_dao.get_by_id(pedido_id)

    def listar_pedidos(self):
        return self.pedido_dao.get_all()

    def actualizar_pedido(self, pedido_vo):
        self.pedido_dao.update(pedido_vo)

    def eliminar_pedido(self, pedido_id):
        self.pedido_dao.delete(pedido_id)

    # ==========================
    # DETALLE PEDIDO
    # ==========================

    def agregar_producto(
        self,
        pedido_id,
        producto_id,
        cantidad,
        precio
    ):

        detalle = PedidoProductoVO(
            id_pedido=pedido_id,
            id_producto=producto_id,
            cantidad=cantidad,
            precio_unitario=precio
        )

        self.detalle_dao.add_producto(detalle)

    # ==========================
    # TOTAL PEDIDO
    # ==========================

    def calcular_total(self, pedido_id):

        detalles = self.detalle_dao.get_by_pedido(
            pedido_id
        )

        total = sum(
            d.cantidad * d.precio_unitario
            for d in detalles
        )

        self.pedido_dao.update_total(
            pedido_id,
            total
        )

        return total

    # ==========================
    # ESTADOS
    # ==========================

    def cancelar_pedido(self, pedido_id):

        self.pedido_dao.update_estado(
            pedido_id,
            "cancelado"
        )

    def cambiar_estado(
        self,
        pedido_id,
        nuevo_estado
    ):

        estados_validos = [

            "pendiente",
            "en_proceso",
            "servido",
            "cancelado"

        ]

        if nuevo_estado not in estados_validos:
            raise Exception(
                "Estado inválido"
            )

        estado_actual = self.pedido_dao.get_estado(
            pedido_id
        )

        transiciones = {

            "pendiente": [
                "en_proceso",
                "cancelado"
            ],

            "en_proceso": [
                "servido",
                "cancelado"
            ],

            "servido": [],

            "cancelado": []

        }

        if nuevo_estado not in transiciones.get(
            estado_actual,
            []
        ):
            raise Exception(
                f"No puedes pasar de "
                f"{estado_actual} "
                f"a {nuevo_estado}"
            )

        self.pedido_dao.update_estado(
            pedido_id,
            nuevo_estado
        )

    # ==========================
    # FACTURA
    # ==========================

    def generar_factura(self, pedido_id):

        total = self.calcular_total(
            pedido_id
        )

        factura_id = self.factura_dao.create(
            pedido_id,
            total
        )

        return factura_id

    # ==========================
    # PAGO
    # ==========================

    def registrar_pago(
        self,
        factura_id,
        monto,
        metodo
    ):

        pago_id = self.pago_dao.create(
            factura_id,
            monto,
            metodo
        )

        return pago_id