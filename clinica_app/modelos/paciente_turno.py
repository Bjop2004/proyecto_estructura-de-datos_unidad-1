from dataclasses import dataclass
import math


@dataclass(frozen=True)
class PacienteTurno:
    """Registro inmutable que agrupa los datos compuestos de un turno médico."""
    cedula: str                 # Texto (10 dígitos)
    nombres: str                # Texto
    edad: int                   # Entero
    especialidad: str           # Texto
    consultorio: str            # Carácter único ('A', 'B' o 'C')
    dia_index: int              # Entero (fila 0..4)
    hora_index: int             # Entero (columna 0..3)
    valor_consulta: float       # Real
    atencion_prioritaria: bool  # Lógico

    def __post_init__(self) -> None:
        if not isinstance(self.cedula, str) or len(self.cedula) != 10 or not self.cedula.isdigit():
            raise ValueError("La cédula debe tener exactamente 10 dígitos.")
        if not isinstance(self.nombres, str) or not self.nombres.strip():
            raise ValueError("El nombre no puede estar vacío.")
        if not isinstance(self.edad, int) or isinstance(self.edad, bool) or not 0 <= self.edad <= 120:
            raise ValueError("La edad debe estar entre 0 y 120 años.")
        if not isinstance(self.especialidad, str) or not self.especialidad.strip():
            raise ValueError("La especialidad no puede estar vacía.")
        if self.consultorio not in ("A", "B", "C"):
            raise ValueError("El consultorio debe ser A, B o C.")
        if not isinstance(self.dia_index, int) or isinstance(self.dia_index, bool):
            raise ValueError("El índice del día debe ser un entero.")
        if not isinstance(self.hora_index, int) or isinstance(self.hora_index, bool):
            raise ValueError("El índice del horario debe ser un entero.")
        if not isinstance(self.valor_consulta, (int, float)) or isinstance(self.valor_consulta, bool):
            raise TypeError("El valor de la consulta debe ser numérico.")
        if self.valor_consulta <= 0 or not math.isfinite(float(self.valor_consulta)):
            raise ValueError("El valor de la consulta debe ser mayor a 0.")
        if not isinstance(self.atencion_prioritaria, bool):
            raise TypeError("La atención prioritaria debe ser verdadero o falso.")