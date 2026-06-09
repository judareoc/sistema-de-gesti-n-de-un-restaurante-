from model.postgresql.cliente_model import Cliente

class ClienteRepository:

    def get_all(self):
        return Cliente.select()

    def get_by_id(self, cliente_id):
        return Cliente.get_by_id(cliente_id)

    def create(self, nombre, telefono, email):

        return Cliente.create(
            nombre=nombre,
            telefono=telefono,
            email=email
        )

    def update(self, cliente_id, datos):

        query = (
            Cliente
            .update(**datos)
            .where(Cliente.id == cliente_id)
        )

        return query.execute()

    def delete(self, cliente_id):

        return (
            Cliente
            .delete()
            .where(Cliente.id == cliente_id)
            .execute()
        )