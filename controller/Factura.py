from service.Factura_service import FacturaService
from command.command_manager import CommandManager

from command.Command_Factura import *


class FacturaController:

    def __init__(self):
        self.service = FacturaService()
        self.manager = CommandManager()

    def crear_factura(self, pedido_id, total):
        return self.service.crear_factura(
            pedido_id,
            total
        )

    def obtener_factura(self, factura_id):
        return self.service.obtener_factura(
            factura_id
        )

    def listar_facturas(self):
        return self.service.listar_facturas()

    def actualizar_factura(self, factura_id, total):

        cmd = ActualizarFacturaCommand(
            self.service,
            factura_id,
            total
        )

        self.manager.ejecutar(cmd)

    def eliminar_factura(self, factura_id):

        cmd = EliminarFacturaCommand(
            self.service,
            factura_id
        )

        self.manager.ejecutar(cmd)