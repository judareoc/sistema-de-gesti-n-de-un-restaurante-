from service.pedido_service import PedidoService

from command.command_manager import CommandManager
from command.Command_Pedido import *


class PedidoController:

    def __init__(self):

        self.service = PedidoService()
        self.manager = CommandManager()

    def crear_pedido(self, pedido_vo):

        cmd = CrearPedidoCommand(
            self.service,
            pedido_vo
        )

        self.manager.ejecutar(cmd)

        return cmd.pedido_id

    def agregar_producto(
        self,
        pedido_id,
        producto_id,
        cantidad,
        precio
    ):

        cmd = AgregarProductoCommand(
            self.service,
            pedido_id,
            producto_id,
            cantidad,
            precio
        )

        self.manager.ejecutar(cmd)

    def generar_factura(self, pedido_id):

        cmd = GenerarFacturaCommand(
            self.service,
            pedido_id
        )

        self.manager.ejecutar(cmd)

        return cmd.factura_id

    def registrar_pago(
        self,
        factura_id,
        monto,
        metodo
    ):

        cmd = RegistrarPagoCommand(
            self.service,
            factura_id,
            monto,
            metodo
        )

        self.manager.ejecutar(cmd)

    def deshacer(self):
        self.manager.undo()