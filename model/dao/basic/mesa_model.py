from peewee import Model, AutoField, IntegerField, CharField
from .database import db

class MesaModel(Model):
    id = AutoField()
    numero_mesa = IntegerField()
    capacidad = IntegerField()
    ubicacion = CharField()
    estado = CharField()

    class Meta:
        database = db
        table_name = "mesa"