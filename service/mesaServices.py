from model.dao.basic.mesa_dao import MesaDAO

class MesaService:

    def __init__(self):
        self.dao = MesaDAO()

    def crear_mesa(self, mesa_vo):
        return self.dao.create(mesa_vo)

    def obtener_mesa(self, mesa_id):
        return self.dao.get_by_id(mesa_id)

    def listar_mesas(self):
        return self.dao.get_all()

    def actualizar_mesa(self, mesa_vo):
        return self.dao.update(mesa_vo)

    def eliminar_mesa(self, mesa_id):
        return self.dao.delete(mesa_id)

    def asignar_mesa(self, mesa_id):

        mesa = self.dao.get_by_id(mesa_id)

        if not mesa:
            raise Exception("Mesa no encontrada")

        if mesa.estado == "ocupada":
            raise Exception("Mesa ya ocupada")

        self.dao.update_estado(mesa_id, "ocupada")

    def liberar_mesa(self, mesa_id):

        mesa = self.dao.get_by_id(mesa_id)

        if not mesa:
            raise Exception("Mesa no encontrada")

        self.dao.update_estado(mesa_id, "libre")