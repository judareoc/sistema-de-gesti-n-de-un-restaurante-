from model.dao.basic.cliente_dao import ClienteDAO

class ClienteService:

    def __init__(self):
        self.dao = ClienteDAO()

    def crear_cliente(self, cliente_vo):
        # regla simple
        if not cliente_vo.nombre:
            raise Exception("Nombre requerido")

        return self.dao.create(cliente_vo)