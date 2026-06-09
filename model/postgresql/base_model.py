from peewee import *

db = PostgresqlDatabase(
    'restaurante_distribuido',
    user='postgres',
    password='Juan221702',
    host='localhost',
    port=5432
)

class BaseModel(Model):

    class Meta:
        database = db