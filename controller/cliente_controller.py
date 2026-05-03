from service.cliente_service import ClienteService
from command.crear_cliente_command import CrearClienteCommand
from command.command_manager import CommandManager

class ClienteController:

    def __init__(self):
        self.service = ClienteService()
        self.manager = CommandManager()

    def crear_cliente(self, cliente_vo):
        cmd = CrearClienteCommand(self.service, cliente_vo)
        self.manager.ejecutar(cmd)

        return cmd.cliente_id