from command.base_command import Command


class CrearReservaCommand(Command):

    def __init__(self, service, reserva_vo):
        self.service = service
        self.reserva_vo = reserva_vo
        self.reserva_id = None

    def execute(self):
        self.reserva_id = self.service.crear_reserva(
            self.reserva_vo
        )

    def undo(self):
        if self.reserva_id:
            self.service.eliminar_reserva(
                self.reserva_id
            )
            
from command.base_command import Command


class ActualizarReservaCommand(Command):

    def __init__(self, service, reserva_vo):
        self.service = service
        self.reserva_vo = reserva_vo

    def execute(self):
        self.service.actualizar_reserva(
            self.reserva_vo
        )

    def undo(self):
        pass
            
class EliminarReservaCommand(Command):

    def __init__(self, service, reserva_id):
        self.service = service
        self.reserva_id = reserva_id

    def execute(self):
        self.service.eliminar_reserva(
            self.reserva_id
        )

    def undo(self):
        pass
    
    


class ConfirmarReservaCommand(Command):

    def __init__(self, service, reserva_id):
        self.service = service
        self.reserva_id = reserva_id

    def execute(self):
        self.service.confirmar_reserva(
            self.reserva_id
        )

    def undo(self):
        pass
    
class CancelarReservaCommand(Command):

    def __init__(self, service, reserva_id):
        self.service = service
        self.reserva_id = reserva_id

    def execute(self):
        self.service.cancelar_reserva(
            self.reserva_id
        )

    def undo(self):
        pass
