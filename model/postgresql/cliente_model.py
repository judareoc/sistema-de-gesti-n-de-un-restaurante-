from peewee import *
from .base_model import BaseModel

class Cliente(BaseModel):

    nombre = CharField(max_length=100)

    telefono = CharField(max_length=20)

    email = CharField(max_length=100)

    class Meta:
        table_name = 'clientes'