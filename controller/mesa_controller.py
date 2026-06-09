from service.mesaServices import MesaService
from command.command_manager import CommandManager
from command.Command_mesa import *


class MesaController:

    def __init__(self):
        self.service = MesaService()
        self.manager = CommandManager()

    def crear(self, mesa_vo):
        cmd = CrearMesaCommand(self.service, mesa_vo)
        self.manager.ejecutar(cmd)

    def actualizar(self, mesa_vo):
        cmd = ActualizarMesaCommand(self.service, mesa_vo)
        self.manager.ejecutar(cmd)

    def eliminar(self, mesa_id):
        cmd = EliminarMesaCommand(self.service, mesa_id)
        self.manager.ejecutar(cmd)

    def asignar(self, mesa_id):
        cmd = AsignarMesaCommand(self.service, mesa_id)
        self.manager.ejecutar(cmd)

    def liberar(self, mesa_id):
        cmd = LiberarMesaCommand(self.service, mesa_id)
        self.manager.ejecutar(cmd)

    def deshacer(self):
        self.manager.undo()