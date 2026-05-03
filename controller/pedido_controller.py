from service.pedido_service import PedidoService
from command.crear_pedido_command import CrearPedidoCommand
from command.command_manager import CommandManager

class PedidoController:

    def __init__(self):
        self.service = PedidoService()
        self.manager = CommandManager()

    def crear_pedido(self, pedido_vo):
        cmd = CrearPedidoCommand(self.service, pedido_vo)
        self.manager.ejecutar(cmd)

    def deshacer(self):
        self.manager.deshacer()