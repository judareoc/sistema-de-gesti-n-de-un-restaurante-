from controller.pedido_controller import PedidoController
from model.vo.PedidoVO import PedidoVO

def main():
    controller = PedidoController()

    print("\n=== 1. CREAR PEDIDO ===")

    pedido = PedidoVO(
        id_pedido=0,
        id_cliente=1,
        id_mesa=1,
        total=0,
        estado=""
    )

    controller.crear_pedido(pedido)

    # 🔥 obtener ID del pedido creado
    pedido_id = controller.manager.history[-1].pedido_id

    print("Pedido creado con ID:", pedido_id)


    print("\n=== 2. AGREGAR PRODUCTOS ===")

    # ⚠️ producto_id debe existir en BD
    controller.service.agregar_producto(
        pedido_id,
        producto_id=1,
        cantidad=2,
        precio=10000
    )

    controller.service.agregar_producto(
        pedido_id,
        producto_id=1,
        cantidad=1,
        precio=15000
    )

    print("Productos agregados correctamente")


    print("\n=== 3. CALCULAR TOTAL ===")

    total = controller.service.calcular_total(pedido_id)
    print("Total del pedido:", total)


    print("\n=== 4. GENERAR FACTURA ===")

    factura_id = controller.service.generar_factura(pedido_id)
    print("Factura generada con ID:", factura_id)


    print("\n=== 5. UNDO (CANCELAR PEDIDO) ===")

    controller.deshacer()
    print("Pedido cancelado correctamente")


if __name__ == "__main__":
    main()