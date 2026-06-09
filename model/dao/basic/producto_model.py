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

    @classmethod
    def create_producto(cls, nombre, descripcion, precio, disponible):
        return cls.create(
            nombre=nombre,
            descripcion=descripcion,
            precio=precio,
            disponible=disponible
        )

    @classmethod
    def get_all(cls):
        return cls.select()

    @classmethod
    def get_by_id(cls, id_producto):
        return cls.get_or_none(cls.id == id_producto)

    @classmethod
    def update_producto(cls, id_producto, nombre, descripcion, precio, disponible):
        producto = cls.get_or_none(cls.id == id_producto)

        if producto is None:
            return False

        producto.nombre = nombre
        producto.descripcion = descripcion
        producto.precio = precio
        producto.disponible = disponible

        producto.save()
        return True

    @classmethod
    def delete_producto(cls, id_producto):
        producto = cls.get_or_none(cls.id == id_producto)

        if producto is None:
            return False

        producto.delete_instance()
        return True