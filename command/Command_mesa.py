from command.base_command import Command

class AsignarMesaCommand(Command):

    def __init__(self, service, mesa_id):
        self.service = service
        self.mesa_id = mesa_id

    def execute(self):
        self.service.asignar_mesa(self.mesa_id)

    def undo(self):
        self.service.liberar_mesa(self.mesa_id)
        
class LiberarMesaCommand(Command):

    def __init__(self, service, mesa_id):
        self.service = service
        self.mesa_id = mesa_id

    def execute(self):
        self.service.liberar_mesa(self.mesa_id)

    def undo(self):
        self.service.asignar_mesa(self.mesa_id)
        

class CrearMesaCommand(Command):

    def __init__(self, service, mesa_vo):
        self.service = service
        self.mesa_vo = mesa_vo
        self.mesa_id = None

    def execute(self):
        self.mesa_id = self.service.crear_mesa(self.mesa_vo)

    def undo(self):
        if self.mesa_id:
            self.service.eliminar_mesa(self.mesa_id)
            
class ActualizarMesaCommand(Command):

    def __init__(self, service, mesa_vo):
        self.service = service
        self.mesa_vo = mesa_vo

    def execute(self):
        self.service.actualizar_mesa(self.mesa_vo)

    def undo(self):
        pass
    
    
class EliminarMesaCommand(Command):

    def __init__(self, service, mesa_id):
        self.service = service
        self.mesa_id = mesa_id

    def execute(self):
        self.service.eliminar_mesa(self.mesa_id)

    def undo(self):
        pass