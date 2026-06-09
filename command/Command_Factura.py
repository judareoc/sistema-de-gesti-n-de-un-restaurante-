from command.base_command import Command


class ActualizarFacturaCommand(Command):

    def __init__(self, service, factura_id, total):
        self.service = service
        self.factura_id = factura_id
        self.total = total

    def execute(self):
        self.service.actualizar_factura(
            self.factura_id,
            self.total
        )

    def undo(self):
        pass
    
class EliminarFacturaCommand(Command):

    def __init__(self, service, factura_id):
        self.service = service
        self.factura_id = factura_id

    def execute(self):
        self.service.eliminar_factura(
            self.factura_id
        )

    def undo(self):
        pass