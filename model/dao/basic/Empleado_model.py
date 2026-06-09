from peewee import *

from model.dao.basic.database import db
from model.dao.basic.Cargo_model import CargoModel


class EmpleadoModel(Model):

    id_empleado = AutoField()

    nombre = CharField()

    apellido = CharField()

    telefono = CharField(
        null=True
    )

    fecha_contrato = CharField(
        null=True
    )

    salario = FloatField(
        null=True
    )

    activo = IntegerField(
        default=1
    )

    id_cargo = ForeignKeyField(
        CargoModel,
        backref="empleados",
        column_name="id_cargo"
    )

    class Meta:
        database = db
        table_name = "EMPLEADO"