from mongoengine import *

class LogSistema(Document):

    accion = StringField(required=True)

    usuario = StringField(required=True)

    fecha = DateTimeField(required=True)

    meta = {
        "collection": "logs_sistema"
    }