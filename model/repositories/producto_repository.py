from model.postgresql.producto_model import Producto


class ProductoRepository:

    def get_all(self):
        return Producto.select()

    def get_by_id(self, producto_id):
        return Producto.get_by_id(producto_id)

    def create(
        self,
        nombre,
        precio,
        disponible
    ):

        return Producto.create(
            nombre=nombre,
            precio=precio,
            disponible=disponible
        )

    def update(
        self,
        producto_id,
        datos
    ):

        return (
            Producto
            .update(**datos)
            .where(
                Producto.id == producto_id
            )
            .execute()
        )

    def delete(
        self,
        producto_id
    ):

        return (
            Producto
            .delete()
            .where(
                Producto.id == producto_id
            )
            .execute()
        )

    def buscar_por_nombre(
        self,
        nombre
    ):

        return (
            Producto
            .select()
            .where(
                Producto.nombre.contains(nombre)
            )
        )

    def productos_disponibles(self):

        return (
            Producto
            .select()
            .where(
                Producto.disponible == 1
            )
        )