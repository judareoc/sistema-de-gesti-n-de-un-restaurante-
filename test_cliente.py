from model.repositories.cliente_repository import ClienteRepository

repo = ClienteRepository()

print("===== CREATE =====")

cliente = repo.create(
    "Carlos",
    "3001111111",
    "carlos@gmail.com"
)

print(cliente.id)

print("\n===== READ =====")

for c in repo.get_all():

    print(
        c.id,
        c.nombre
    )

print("\n===== UPDATE =====")

repo.update(
    cliente.id,
    {
        "nombre":"Carlos Actualizado"
    }
)

cliente_actualizado = repo.get_by_id(cliente.id)

print(cliente_actualizado.nombre)

print("\n===== DELETE =====")

repo.delete(cliente.id)

print("Eliminado")