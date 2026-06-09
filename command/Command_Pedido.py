from command.base_command import Command

class CrearPedidoCommand(Command):

    def __init__(self, service, pedido_vo):
        self.service = service
        self.pedido_vo = pedido_vo
        self.pedido_id = None

    def execute(self):
        self.pedido_id = self.service.crear_pedido(
            self.pedido_vo
        )

    def undo(self):
        if self.pedido_id:
            self.service.eliminar_pedido(
                self.pedido_id
            )
        
class AgregarProductoCommand(Command):

    def __init__(
        self,
        service,
        pedido_id,
        producto_id,
        cantidad,
        precio
    ):
        self.service = service
        self.pedido_id = pedido_id
        self.producto_id = producto_id
        self.cantidad = cantidad
        self.precio = precio

    def execute(self):

        self.service.agregar_producto(
            self.pedido_id,
            self.producto_id,
            self.cantidad,
            self.precio
        )

    def undo(self):
        print("Undo producto pendiente")
        
    
class GenerarFacturaCommand(Command):

    def __init__(self, service, pedido_id):
        self.service = service
        self.pedido_id = pedido_id
        self.factura_id = None

    def execute(self):

        self.factura_id = (
            self.service.generar_factura(
                self.pedido_id
            )
        )

    def undo(self):
        print("Undo factura")
        


class RegistrarPagoCommand(Command):

    def __init__(
        self,
        service,
        factura_id,
        monto,
        metodo
    ):

        self.service = service
        self.factura_id = factura_id
        self.monto = monto
        self.metodo = metodo

    def execute(self):

        self.service.registrar_pago(
            self.factura_id,
            self.monto,
            self.metodo
        )

    def undo(self):
        print("Undo pago")