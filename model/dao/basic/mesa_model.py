from peewee import *
from model.dao.basic.database import db

class MesaModel(Model):
    id = AutoField()

   
    numero = IntegerField()   
    capacidad = IntegerField()
    estado = CharField()

    class Meta:
        database = db
        table_name = "mesas"