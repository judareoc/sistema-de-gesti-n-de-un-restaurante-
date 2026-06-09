
from dataclasses import dataclass


@dataclass
class EmpleadoVO:

    id_empleado: int
    nombre: str
    apellido: str
    telefono: str
    fecha_contrato: str
    salario: float
    activo: int
    id_cargo: int