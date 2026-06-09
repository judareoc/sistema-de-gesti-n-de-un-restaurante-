from model.postgresql.pedido_model import Pedido
from model.postgresql.cliente_model import Cliente

query = (
    Pedido
    .select(
        Pedido,
        Cliente
    )
    .join(Cliente)
)

for pedido in query:

    print(
        pedido.id,
        pedido.cliente.nombre
    )