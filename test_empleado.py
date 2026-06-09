from controller.Empleado import EmpleadoController
from model.vo.EmpleadoVO import EmpleadoVO

controller = EmpleadoController()

# ====================================
# CREATE
# ====================================

print("=== CREAR EMPLEADO ===")

empleado = EmpleadoVO(
    id_empleado=0,
    nombre="Juan",
    apellido="Restrepo",
    telefono="3001234567",
    fecha_contrato="2026-06-07",
    salario=2500000,
    activo=1,
    id_cargo=1
)

empleado_id = controller.crear_empleado(empleado)

print(f"Empleado creado ID: {empleado_id}")

# ====================================
# READ BY ID
# ====================================

print("\n=== OBTENER EMPLEADO ===")

emp = controller.obtener_empleado(empleado_id)

if emp:
    print(
        emp.id_empleado,
        emp.nombre,
        emp.apellido,
        emp.telefono,
        emp.salario
    )

# ====================================
# LISTAR
# ====================================

print("\n=== LISTAR EMPLEADOS ===")

for e in controller.listar_empleados():

    print(
        e.id_empleado,
        e.nombre,
        e.apellido,
        e.telefono,
        e.salario,
        e.id_cargo.id_cargo
    )

# ====================================
# UPDATE
# ====================================

print("\n=== ACTUALIZAR EMPLEADO ===")

empleado_actualizado = EmpleadoVO(
    id_empleado=empleado_id,
    nombre="Juan Camilo",
    apellido="Restrepo",
    telefono="3119998888",
    fecha_contrato="2026-06-07",
    salario=3000000,
    activo=1,
    id_cargo=1
)

controller.actualizar_empleado(
    empleado_actualizado
)

print("Empleado actualizado")

# ====================================
# CONSULTAR ACTUALIZADO
# ====================================

print("\n=== EMPLEADO ACTUALIZADO ===")

emp = controller.obtener_empleado(empleado_id)

print(
    emp.id_empleado,
    emp.nombre,
    emp.apellido,
    emp.telefono,
    emp.salario
)

# ====================================
# DELETE
# ====================================

print("\n=== ELIMINAR EMPLEADO ===")

controller.eliminar_empleado(
    empleado_id
)

print("Empleado eliminado")

# ====================================
# VERIFICAR ELIMINACIÓN
# ====================================

print("\n=== VERIFICACIÓN ===")

emp = controller.obtener_empleado(
    empleado_id
)

if emp is None:
    print("El empleado ya no existe")
else:
    print("Error: aún existe")