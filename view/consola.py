from controller.pedido_controller import PedidoController
from model.vo.PedidoVO import PedidoVO

def main():
    controller = PedidoController()

    pedido = PedidoVO(
        id_pedido=0,
        id_empleado=1,
        id_mesa=1,
        fecha_hora="2025-01-01",
        estado="",
        tipo="local",
        total=0
    )

    print("Creando pedido...")
    controller.crear_pedido(pedido)

    print("Deshaciendo pedido...")
    controller.deshacer()

if __name__ == "__main__":
    main()