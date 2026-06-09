from peewee import *
from model.dao.basic.database import db


class CargoModel(Model):

    id_cargo = AutoField()

    nombre_cargo = CharField(
        column_name="nombre_cargo"
    )

    descripcion = TextField(
        null=True
    )

    class Meta:
        database = db
        table_name = "CARGO"