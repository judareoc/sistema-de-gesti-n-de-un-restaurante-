# test_connection.py

from model.postgresql.base_model import db

try:
    db.connect()
    print("Conexion exitosa")
except Exception as e:
    print(e)