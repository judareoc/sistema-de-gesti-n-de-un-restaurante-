from command.command_manager import CommandManager
from service.Empleado_service import EmpleadoService
from command.Command_Empleado import *


class EmpleadoController:

    def __init__(self):

        self.service = EmpleadoService()

        self.manager = CommandManager()

    def crear_empleado(self, empleado):

        cmd = CrearEmpleadoCommand(
            self.service,
            empleado
        )

        self.manager.ejecutar(cmd)

        return cmd.id_empleado

        self.manager.ejecutar(cmd)

    def actualizar_empleado(self, vo):

        cmd = ActualizarEmpleadoCommand(
            self.service,
            vo
        )

        self.manager.ejecutar(cmd)

    def eliminar_empleado(self, empleado_id):

        cmd = EliminarEmpleadoCommand(
            self.service,
            empleado_id
        )

        self.manager.ejecutar(cmd)

    def obtener_empleado(self, empleado_id):

        return self.service.obtener_empleado(
            empleado_id
        )

    def listar_empleados(self):

        return self.service.listar_empleados()