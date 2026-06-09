from mongoengine import connect

connect(
    db="restaurante_distribuido",
    host="localhost",
    port=27017
)

print("MongoDB conectado correctamente")