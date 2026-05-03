from model.vo.MesaVO import MesaVO
from .mesa_model import MesaModel

class MesaDAO:

    def create(self, vo: MesaVO):
        obj = MesaModel.create(
            numero_mesa=vo.numero_mesa,
            capacidad=vo.capacidad,
            ubicacion=vo.ubicacion,
            estado=vo.estado
        )
        return obj.id

    def get_disponibles(self):
        return [
            MesaVO(
                id_mesa=m.id,
                numero_mesa=m.numero_mesa,
                capacidad=m.capacidad,
                ubicacion=m.ubicacion,
                estado=m.estado
            )
            for m in MesaModel.select().where(MesaModel.estado == "libre")
        ]

    def update_estado(self, mesa_id, estado):
        return MesaModel.update(estado=estado).where(MesaModel.id == mesa_id).execute()