# cliente_model.py
from peewee import Model, AutoField, CharField
from .database import db


class ClienteModel(Model):
    id = AutoField()
    nombre = CharField()
    apellido = CharField()
    telefono = CharField(unique=True)
    email = CharField(null=True)

    

    class Meta:
        database = db
        table_name = "clientes"