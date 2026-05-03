from command.base_command import Command

class CrearPedidoCommand(Command):

    def __init__(self, service, pedido_vo):
        self.service = service
        self.pedido_vo = pedido_vo
        self.pedido_id = None

    def execute(self):
        self.pedido_id = self.service.crear_pedido(self.pedido_vo)

        # agregar producto de prueba
        self.service.agregar_producto(self.pedido_id, 1, 2, 10000)

        self.service.calcular_total(self.pedido_id)

    def undo(self):
        self.service.cancelar_pedido(self.pedido_id)