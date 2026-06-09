from peewee import *
from .base_model import BaseModel

class Producto(BaseModel):

    nombre = CharField()

    precio = DecimalField()

    disponible = IntegerField()

    class Meta:
        table_name = 'productos'