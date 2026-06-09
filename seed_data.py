from model.postgresql.cliente_model import Cliente
from model.postgresql.mesa_model import Mesa
from model.postgresql.empleado_model import Empleado
from model.postgresql.pedido_model import Pedido

print("=== CREANDO DATOS ===")

cliente = Cliente.create(
    nombre="Juan Restrepo",
    telefono="3009999999",
    email="juan@test.com"
)

mesa = Mesa.create(
    numero=10,
    capacidad=4,
    estado="libre"
)

empleado = Empleado.create(
    nombre="Carlos",
    apellido="Perez",
    telefono="3111111111",
    salario=1500000,
    fecha_contrato="2026-06-07",
    activo=1,
    cargo_id=1
)

pedido = Pedido.create(
    cliente=cliente,
    mesa=mesa,
    empleado=empleado,
    total=50000,
    estado="en_proceso",
    es_reversion=0
)

print("Cliente:", cliente.id)
print("Mesa:", mesa.id)
print("Empleado:", empleado.id)
print("Pedido:", pedido.id)