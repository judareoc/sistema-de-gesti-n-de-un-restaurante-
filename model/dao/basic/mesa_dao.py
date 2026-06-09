from model.dao.basic.mesa_model import MesaModel
from model.dao.basic.mesa_model import MesaModel


class MesaDAO:

    # CREATE
    def create(self, mesa_vo):

        mesa = MesaModel.create(
            numero=mesa_vo.numero_mesa,
            capacidad=mesa_vo.capacidad,
            estado=mesa_vo.estado
        )

        return mesa.id

    # READ por id
    def get_by_id(self, mesa_id):
        return MesaModel.get_or_none(
            MesaModel.id == mesa_id
        )

    # READ todos
    def get_all(self):
        return list(
            MesaModel.select()
        )

    # UPDATE completo
    def update(self, mesa_vo):

        return MesaModel.update(
            numero=mesa_vo.numero,
            capacidad=mesa_vo.capacidad,
            estado=mesa_vo.estado
        ).where(
            MesaModel.id == mesa_vo.id_mesa
        ).execute()

    # UPDATE solo estado
    def update_estado(self, mesa_id, estado):

        return MesaModel.update(
            estado=estado
        ).where(
            MesaModel.id == mesa_id
        ).execute()

    # DELETE
    def delete(self, mesa_id):

        return MesaModel.delete().where(
            MesaModel.id == mesa_id
        ).execute()