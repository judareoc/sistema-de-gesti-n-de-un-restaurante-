from controller.cliente_controller import ClienteController
from model.vo.ClienteVO import ClienteVO

def main():
    controller = ClienteController()

    print("=== CREAR CLIENTE ===")

    cliente = ClienteVO(
        id_cliente=0,
        nombre="Juan Restrepo",
        telefono="3001234567",
        email="juan@test.com"
    )

    cliente_id = controller.crear_cliente(cliente)

    print("Cliente creado con ID:", cliente_id)


if __name__ == "__main__":
    main()