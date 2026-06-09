from model.dao.basic.Empleado_model import EmpleadoModel



class EmpleadoDAO:

    def create(self, vo):

        obj = EmpleadoModel.create(
            nombre=vo.nombre,
            apellido=vo.apellido,
            telefono=vo.telefono,
            fecha_contrato=vo.fecha_contrato,
            salario=vo.salario,
            activo=vo.activo,
            id_cargo=vo.id_cargo
        )

        return obj.id_empleado

    def get_by_id(self, empleado_id):

        return EmpleadoModel.get_or_none(
            EmpleadoModel.id_empleado == empleado_id
        )

    def get_all(self):

        return list(
            EmpleadoModel.select()
        )

    def update(self, vo):

        return (
            EmpleadoModel.update(
                nombre=vo.nombre,
                apellido=vo.apellido,
                telefono=vo.telefono,
                fecha_contrato=vo.fecha_contrato,
                salario=vo.salario,
                activo=vo.activo,
                id_cargo=vo.id_cargo
            )
            .where(
                EmpleadoModel.id_empleado == vo.id_empleado
            )
            .execute()
        )

    def delete(self, empleado_id):

        return (
            EmpleadoModel.delete()
            .where(
                EmpleadoModel.id_empleado == empleado_id
            )
            .execute()
        )