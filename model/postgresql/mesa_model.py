from peewee import *
from .base_model import BaseModel

class Mesa(BaseModel):

    numero = IntegerField()

    capacidad = IntegerField()

    estado = CharField(max_length=20)

    class Meta:
        table_name = 'mesas'