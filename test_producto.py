from model.repositories.producto_repository import ProductoRepository

repo = ProductoRepository()

print("=" * 50)
print("CRUD PRODUCTOS")
print("=" * 50)

# CREATE

producto = repo.create(
    nombre="Hamburguesa Especial",
    precio=25000,
    disponible=1
)

print("\nProducto creado")

print(
    producto.id,
    producto.nombre,
    producto.precio,
    producto.disponible
)

# READ

print("\nTodos los productos")

for p in repo.get_all():

    print(
        p.id,
        p.nombre,
        p.precio,
        p.disponible
    )

# UPDATE

repo.update(
    producto.id,
    {
        "precio": 30000,
        "disponible": 0
    }
)

producto_actualizado = repo.get_by_id(
    producto.id
)

print("\nProducto actualizado")

print(
    producto_actualizado.id,
    producto_actualizado.nombre,
    producto_actualizado.precio,
    producto_actualizado.disponible
)

# BUSCAR

print("\nBuscar producto")

for p in repo.buscar_por_nombre(
    "Hamburguesa"
):

    print(
        p.id,
        p.nombre
    )

# DISPONIBLES

print("\nProductos disponibles")

for p in repo.productos_disponibles():

    print(
        p.id,
        p.nombre
    )

# DELETE

a=2
repo.delete(a)
print(f"producto con id:{a} fue eliminado")