from peewee import *

from .base_model import BaseModel
from .cliente_model import Cliente
from .mesa_model import Mesa

class Reserva(BaseModel):

    cliente = ForeignKeyField(
        Cliente,
        backref='reservas'
    )

    mesa = ForeignKeyField(
        Mesa,
        backref='reservas'
    )

    fecha = DateTimeField()

    estado = CharField()

    class Meta:
        table_name = 'reservas'