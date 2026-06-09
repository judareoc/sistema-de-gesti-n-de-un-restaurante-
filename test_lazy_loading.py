from model.postgresql.pedido_model import Pedido

pedido = Pedido.get_by_id(3)

print("Pedido encontrado")

print(pedido.id)

print(
    pedido.cliente.nombre
)