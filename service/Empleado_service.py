from model.dao.basic.Empleado_Dao import EmpleadoDAO


class EmpleadoService:

    def __init__(self):
        self.dao = EmpleadoDAO()

    def crear_empleado(self, vo):
        return self.dao.create(vo)

    def obtener_empleado(self, empleado_id):
        return self.dao.get_by_id(empleado_id)

    def listar_empleados(self):
        return self.dao.get_all()

    def actualizar_empleado(self, vo):
        return self.dao.update(vo)

    def eliminar_empleado(self, empleado_id):
        return self.dao.delete(empleado_id)

    def cambiar_estado(self, empleado_id, estado):
        return self.dao.update_estado(
            empleado_id,
            estado
        )