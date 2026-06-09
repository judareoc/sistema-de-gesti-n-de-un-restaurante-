from datetime import datetime
from db.mongo_connection import *

from model.repositories.log_sistema_repository import (
    LogSistemaRepository
)

repo = LogSistemaRepository()

repo.create(
    accion="CREAR CLIENTE",
    usuario="Cajero",
    fecha=datetime.now()
)

print("Logs registrados")

for log in repo.get_all():

    print(
        log.id,
        log.accion,
        log.usuario
    )