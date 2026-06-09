from datetime import datetime

from model.repositories.historial_pago_repository import HistorialPagoRepository

repo = HistorialPagoRepository()

historial = repo.create(
    pago_id=1,
    factura_id=1,
    monto=50000,
    metodo="EFECTIVO",
    estado="PAGADO",
    fecha=datetime.now()
)

print("Historial creado")

for h in repo.get_all():

    print(
        h.id,
        h.pago_id,
        h.factura_id,
        h.monto,
        h.metodo,
        h.estado,
        h.fecha
    )