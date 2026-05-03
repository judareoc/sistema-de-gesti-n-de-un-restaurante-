from command.base_command import Command

class CrearClienteCommand(Command):

    def __init__(self, service, cliente_vo):
        self.service = service
        self.cliente_vo = cliente_vo
        self.cliente_id = None

    def execute(self):
        self.cliente_id = self.service.crear_cliente(self.cliente_vo)

    def undo(self):
        print("Undo cliente (opcional implementar delete)")