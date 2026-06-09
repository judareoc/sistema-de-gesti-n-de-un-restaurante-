from model.dao.custom.reserva_dao import ReservaDAO


class ReservaService:

    def __init__(self):
        self.dao = ReservaDAO()

    # CREATE
    def crear_reserva(self, reserva_vo):

        if not reserva_vo.estado:
            reserva_vo.estado = "pendiente"

        return self.dao.create(reserva_vo)

    # READ
    def obtener_reserva(self, reserva_id):
        return self.dao.get_by_id(reserva_id)

    # READ ALL
    def listar_reservas(self):
        return self.dao.get_all()

    # UPDATE
    def actualizar_reserva(self, reserva_vo):
        self.dao.update(reserva_vo)

    # DELETE
    def eliminar_reserva(self, reserva_id):
        self.dao.delete(reserva_id)

    # CONFIRMAR
    def confirmar_reserva(self, reserva_id):

        reserva = self.dao.get_by_id(reserva_id)

        if not reserva:
            raise Exception("Reserva no encontrada")

        self.dao.update_estado(
            reserva_id,
            "confirmada"
        )

    # CANCELAR
    def cancelar_reserva(self, reserva_id):

        reserva = self.dao.get_by_id(reserva_id)

        if not reserva:
            raise Exception("Reserva no encontrada")

        self.dao.update_estado(
            reserva_id,
            "cancelada"
        )