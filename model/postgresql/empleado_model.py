from peewee import *
from .base_model import BaseModel

class Empleado(BaseModel):

    nombre = CharField()

    apellido = CharField()

    telefono = CharField()

    salario = DecimalField()

    fecha_contrato = CharField()

    activo = IntegerField()

    cargo_id = IntegerField()

    class Meta:
        table_name = 'empleados'