from service.cliente_service import ClienteService
from command.command_manager import CommandManager

from command.Command_Cliente import *

class ClienteController:

    def __init__(self):
        self.service = ClienteService()
        self.manager = CommandManager()

    def crear_cliente(self, cliente_vo):

        cmd = CrearClienteCommand(
            self.service,
            cliente_vo
        )

        self.manager.ejecutar(cmd)

    def actualizar_cliente(self, cliente_vo):

        cmd = ActualizarClienteCommand(
            self.service,
            cliente_vo
        )

        self.manager.ejecutar(cmd)

    def eliminar_cliente(self, cliente_id):

        cmd = EliminarClienteCommand(
            self.service,
            cliente_id
        )

        self.manager.ejecutar(cmd)

    def obtener_cliente(self, cliente_id):
        return self.service.obtener_cliente(
            cliente_id
        )

    def listar_clientes(self):
        return self.service.listar_clientes()

    def deshacer(self):
        self.manager.undo()