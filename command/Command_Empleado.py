from command.base_command import Command


class CrearEmpleadoCommand(Command):

    def __init__(self, service, vo):
        self.service = service
        self.vo = vo

    def execute(self):
        self.id_empleado = self.service.crear_empleado(
            self.vo
        )

    def undo(self):
        self.service.eliminar_empleado(
            self.id_empleado
        )


class ActualizarEmpleadoCommand(Command):

    def __init__(self, service, vo):
        self.service = service
        self.vo = vo

    def execute(self):
        self.service.actualizar_empleado(
            self.vo
        )
        
class EliminarEmpleadoCommand(Command):

    def __init__(self, service, empleado_id):
        self.service = service
        self.empleado_id = empleado_id

    def execute(self):
        self.service.eliminar_empleado(
            self.empleado_id
        )