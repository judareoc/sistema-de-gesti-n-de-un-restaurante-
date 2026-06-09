from model.repositories.pago import PagoRepository
from model.postgresql.factura_model import Factura

repo = PagoRepository()

print("=" * 50)
print("CRUD PAGOS")
print("=" * 50)

factura = Factura.select().first()

# CREATE

pago = repo.create(
    factura=factura,
    monto=factura.total,
    metodo="EFECTIVO",
    estado="pendiente"
)

print("\nPago creado")

print(
    pago.id,
    pago.monto,
    pago.metodo,
    pago.estado
)

# READ

print("\nPagos")

for p in repo.get_all():

    print(
        p.id,
        p.monto,
        p.metodo,
        p.estado
    )

# UPDATE

repo.update(
    pago.id,
    {
        "estado": "pagado"
    }
)

pago_actualizado = repo.get_by_id(
    pago.id
)

print("\nPago actualizado")

print(
    pago_actualizado.id,
    pago_actualizado.estado
)

# DELETE
