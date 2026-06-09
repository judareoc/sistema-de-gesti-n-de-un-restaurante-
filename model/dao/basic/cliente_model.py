from peewee import *
from model.dao.basic.database import db

class ClienteModel(Model):
    id = AutoField()
    nombre = CharField()
    apellido = CharField(null=True)
    telefono = CharField(null=True)
    email = CharField(null=True)
    fecha_registro = DateTimeField(null=True)   

    class Meta:
        database = db
        table_name = "clientes"