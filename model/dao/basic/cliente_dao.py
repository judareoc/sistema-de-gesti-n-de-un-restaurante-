from model.dao.basic.cliente_model import ClienteModel

class ClienteDAO:

    # CREATE
    def create(self, vo):
        obj = ClienteModel.create(
            nombre=vo.nombre,
            apellido=vo.apellido,
            telefono=vo.telefono,
            email=vo.email,
            fecha_registro=vo.fecha_registro or "2025-01-01"
        )
        return obj.id

    # READ
    def get_by_id(self, cliente_id):
        obj = ClienteModel.get_or_none(ClienteModel.id == cliente_id)

        if obj:
            return obj
        return None

    # UPDATE
    def update(self, vo):
        ClienteModel.update(
            nombre=vo.nombre,
            apellido=vo.apellido,
            telefono=vo.telefono,
            email=vo.email,
            fecha_registro=vo.fecha_registro
        ).where(
            ClienteModel.id == vo.id
        ).execute()

    # DELETE
    def delete(self, id_cliente):
        ClienteModel.delete().where(ClienteModel.id == id_cliente).execute()

    # LIST
    def get_all(self):
        return list(ClienteModel.select())