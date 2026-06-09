from command.base_command import Command

class CrearClienteCommand(Command):

    def __init__(self, service, cliente_vo):
        self.service = service
        self.cliente_vo = cliente_vo
        self.cliente_id = None

    def execute(self):
        self.cliente_id = self.service.crear_cliente(
            self.cliente_vo
        )

    def undo(self):
        if self.cliente_id:
            self.service.eliminar_cliente(
                self.cliente_id
            )
            
            
class ActualizarClienteCommand(Command):

    def __init__(self, service, cliente_vo):
        self.service = service
        self.cliente_vo = cliente_vo

    def execute(self):
        self.service.actualizar_cliente(
            self.cliente_vo
        )

    def undo(self):
        pass
    
class EliminarClienteCommand(Command):

    def __init__(self, service, cliente_id):
        self.service = service
        self.cliente_id = cliente_id

    def execute(self):
        self.service.eliminar_cliente(
            self.cliente_id
        )

    def undo(self):
        pass