from controller.mesa_controller import MesaController
from model.vo.MesaVO import MesaVO

def main():

    controller = MesaController()

    print("=== CREAR MESA ===")

    mesa = MesaVO(
        id_mesa=0,
        numero_mesa=10,
        capacidad=4,
        estado="libre"
    )

    controller.crear(mesa)

    print("Mesa creada")

    print("\n=== ASIGNAR MESA ===")

    controller.asignar(1)

    print("Mesa asignada")

    print("\n=== LIBERAR MESA ===")

    controller.liberar(1)

    print("Mesa liberada")

    print("\n=== ELIMINAR MESA ===")

    controller.eliminar(1)

    print("Mesa eliminada")


if __name__ == "__main__":
    main()