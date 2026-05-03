from peewee import Model, AutoField, CharField, FloatField, BooleanField
from .database import db

class ProductoModel(Model):
    id = AutoField()
    nombre = CharField()
    descripcion = CharField()
    precio = FloatField()
    disponible = BooleanField()

    class Meta:
        database = db
        table_name = "producto"