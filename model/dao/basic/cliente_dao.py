from model.vo.ClienteVO import ClienteVO
from .cliente_model import ClienteModel

class ClienteDAO:

    def create(self, vo: ClienteVO):
        obj = ClienteModel.create(
            nombre=vo.nombre,
            telefono=vo.telefono,
            email=vo.email
        )
        return obj.id

    def get_by_id(self, cliente_id):
        obj = ClienteModel.get_or_none(ClienteModel.id == cliente_id)

        if not obj:
            return None

        return ClienteVO(
            id_cliente=obj.id,
            nombre=obj.nombre,
            telefono=obj.telefono,
            email=obj.email
        )