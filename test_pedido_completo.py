from controller.pedido_controller import PedidoController
from model.vo.PedidoVO import PedidoVO


controller = PedidoController()

print("=== CREAR PEDIDO ===")

pedido = PedidoVO(
    id_pedido=0,
    id_cliente=1,
    id_mesa=1,
    total=0,
    estado="pendiente",
    es_reversion=0,
    pedido_original_id=None
)

pedido_id = controller.crear_pedido(
    pedido
)

print("Pedido:", pedido_id)

print("\n=== AGREGAR PRODUCTOS ===")

controller.agregar_producto(
    pedido_id,
    1,
    2,
    15000
)

controller.agregar_producto(
    pedido_id,
    2,
    1,
    8000
)

print("Productos agregados")

print("\n=== GENERAR FACTURA ===")

factura_id = controller.generar_factura(
    pedido_id
)

print("Factura:", factura_id)

print("\n=== REGISTRAR PAGO ===")

controller.registrar_pago(
    factura_id,
    38000,
    "efectivo"
)

print("Pago registrado")