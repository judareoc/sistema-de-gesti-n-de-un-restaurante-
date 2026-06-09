from command.command_manager import CommandManager

from command.Command_Reserva import *
from service.reserva_service import ReservaService


class ReservaController:

    def __init__(self):

        self.service = ReservaService()
        self.manager = CommandManager()

    def crear_reserva(self, reserva_vo):

        cmd = CrearReservaCommand(
            self.service,
            reserva_vo
        )

        self.manager.ejecutar(cmd)

        return cmd.reserva_id

    def actualizar_reserva(self, reserva_vo):

        cmd = ActualizarReservaCommand(
            self.service,
            reserva_vo
        )

        self.manager.ejecutar(cmd)

    def eliminar_reserva(self, reserva_id):

        cmd = EliminarReservaCommand(
            self.service,
            reserva_id
        )

        self.manager.ejecutar(cmd)

    def confirmar_reserva(self, reserva_id):

        cmd = ConfirmarReservaCommand(
            self.service,
            reserva_id
        )

        self.manager.ejecutar(cmd)

    def cancelar_reserva(self, reserva_id):

        cmd = CancelarReservaCommand(
            self.service,
            reserva_id
        )

        self.manager.ejecutar(cmd)

    def obtener_reserva(self, reserva_id):

        return self.service.obtener_reserva(
            reserva_id
        )

    def listar_reservas(self):

        return self.service.listar_reservas()