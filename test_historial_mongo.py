from datetime import datetime

from db.mongo_connection import *

from model.repositories.historial_pago_mongo_repository import (
    HistorialPagoMongoRepository
)

repo = HistorialPagoMongoRepository()

historial = repo.create(
    pago_id=1,
    factura_id=1,
    monto=50000,
    metodo="EFECTIVO",
    estado="PAGADO",
    fecha=datetime.now()
)

print("Documento creado")

for h in repo.get_all():

    print(
        h.pago_id,
        h.metodo,
        h.estado
    )