from controller.Reserva import ReservaController

from model.vo.ReservaVO import ReservaVO


controller = ReservaController()

print("=== CREAR RESERVA ===")

reserva = ReservaVO(
    id_cliente=1,
    id_mesa=1,
    fecha="2026-06-10",
    estado="pendiente"
)

reserva_id = controller.crear_reserva(
    reserva
)

print("Reserva creada:", reserva_id)

print("\n=== LISTAR ===")

for r in controller.listar_reservas():
    print(dict(r))

print("\n=== OBTENER ===")

r = controller.obtener_reserva(
    reserva_id
)

print(dict(r))

print("\n=== CONFIRMAR ===")

controller.confirmar_reserva(
    reserva_id
)

print("Reserva confirmada")

print("\n=== CANCELAR ===")

controller.cancelar_reserva(
    reserva_id
)

print("Reserva cancelada")

print("\n=== ELIMINAR ===")

controller.eliminar_reserva(
    reserva_id
)

print("Reserva eliminada")