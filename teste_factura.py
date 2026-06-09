from datetime import date

from model.repositories.facturas import FacturaRepository
from model.postgresql.pedido_model import Pedido

repo = FacturaRepository()

print("=" * 50)
print("CRUD FACTURAS")
print("=" * 50)

pedido = Pedido.select().first()

# CREATE

factura = repo.create(
    pedido=pedido,
    total=pedido.total,
    fecha=date.today()
)

print("\nFactura creada")

print(
    factura.id,
    factura.total,
    factura.fecha
)

# READ

print("\nFacturas")

for f in repo.get_all():

    print(
        f.id,
        f.total,
        f.fecha
    )



factura_actualizada = repo.get_by_id(
    factura.id
)

print("\nFactura actualizada")

print(
    factura_actualizada.id,
    factura_actualizada.total
)
