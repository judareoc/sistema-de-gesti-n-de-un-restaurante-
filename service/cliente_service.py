from model.dao.basic.cliente_dao import ClienteDAO

class ClienteService:

    def __init__(self):
        self.dao = ClienteDAO()

    def crear_cliente(self, vo):
        return self.dao.create(vo)

    def obtener_cliente(self, cliente_id):
        return self.dao.get_by_id(cliente_id)

    def actualizar_cliente(self, vo):
        self.dao.update(vo)

    def eliminar_cliente(self, cliente_id):
        self.dao.delete(cliente_id)

    def listar_clientes(self):
        return self.dao.get_all()