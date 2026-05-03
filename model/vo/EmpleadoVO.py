from dataclasses import dataclass

@dataclass
class EmpleadoVO:
    id_empleado: int
    id_cargo: int
    nombre: str
    apellido: str
    telefono: str
    salario: float
    fecha_contrato: str
    activo: bool