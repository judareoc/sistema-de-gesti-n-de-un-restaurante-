from model.postgresql.empleado_model import Empleado

class EmpleadoRepository:

    def get_all(self):
        return Empleado.select()

    def create(self, nombre, cargo, salario):

        return Empleado.create(
            nombre=nombre,
            cargo=cargo,
            salario=salario
        )