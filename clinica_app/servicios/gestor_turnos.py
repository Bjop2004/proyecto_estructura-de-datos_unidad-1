from modelos.clinica_config import ClinicaConfig
from modelos.paciente_turno import PacienteTurno


class GestorTurnos:
    """Servicio POO que gestiona el vector fijo de turnos y la matriz de disponibilidad."""

    def __init__(self, configuracion: ClinicaConfig) -> None:
        self.__config = configuracion
        filas = len(self.__config.dias_semana)   # 5 días
        columnas = len(self.__config.horarios)   # 4 horarios
        capacidad_maxima = filas * columnas      # 20 turnos

        # Vector de tamaño fijo (sin crecimiento dinámico)
        self.__turnos: list[PacienteTurno | None] = [None] * capacidad_maxima
        # Matriz bidimensional [5 x 4]: True = libre, False = ocupado
        self.__disponibilidad: list[list[bool]] = [
            [True for _ in range(columnas)] for _ in range(filas)
        ]
        self.__total_registrados: int = 0

    @property
    def total_registrados(self) -> int:
        return self.__total_registrados

    @property
    def turnos(self) -> list[PacienteTurno | None]:
        return self.__turnos.copy()

    @property
    def disponibilidad(self) -> list[list[bool]]:
        return [fila.copy() for fila in self.__disponibilidad]

    def registrar_turno(self, nuevo: PacienteTurno) -> bool:
        if not isinstance(nuevo.dia_index, int) or isinstance(nuevo.dia_index, bool):
            raise ValueError("El índice del día debe ser un entero.")
        if not isinstance(nuevo.hora_index, int) or isinstance(nuevo.hora_index, bool):
            raise ValueError("El índice del horario debe ser un entero.")

        filas = len(self.__disponibilidad)
        columnas = len(self.__disponibilidad[0])
        if nuevo.dia_index < 0 or nuevo.dia_index >= filas:
            raise ValueError("El índice del día está fuera de rango.")
        if nuevo.hora_index < 0 or nuevo.hora_index >= columnas:
            raise ValueError("El índice del horario está fuera de rango.")
        if self.__total_registrados >= len(self.__turnos):
            raise OverflowError("La agenda semanal está completamente llena.")

        if not self.__disponibilidad[nuevo.dia_index][nuevo.hora_index]:
            return False  # El horario ya está ocupado

        self.__turnos[self.__total_registrados] = nuevo
        self.__total_registrados += 1
        self.__disponibilidad[nuevo.dia_index][nuevo.hora_index] = False
        return True

    def buscar_por_criterio(self, criterio: str) -> list[PacienteTurno]:
        resultados: list[PacienteTurno] = []
        criterio_lower = criterio.lower()

        for i in range(self.__total_registrados):
            t = self.__turnos[i]
            if t is not None and (
                t.cedula.lower() == criterio_lower
                or criterio_lower in t.especialidad.lower()
            ):
                resultados.append(t)
        return resultados

    def obtener_estadisticas(self) -> dict[str, float | int]:
        filas = len(self.__disponibilidad)
        columnas = len(self.__disponibilidad[0])
        total_celdas = filas * columnas

        ocupados = 0
        for i in range(filas):
            for j in range(columnas):
                if not self.__disponibilidad[i][j]:
                    ocupados += 1

        libres = total_celdas - ocupados
        # Conversión explícita a float para calcular el porcentaje
        porcentaje_ocupacion = (float(ocupados) / float(total_celdas)) * 100.0

        recaudacion = 0.0
        prioritarios = 0
        for i in range(self.__total_registrados):
            t = self.__turnos[i]
            if t is not None:
                recaudacion += t.valor_consulta
                if t.atencion_prioritaria:
                    prioritarios += 1

        return {
            "ocupados": ocupados,
            "libres": libres,
            "porcentaje": porcentaje_ocupacion,
            "recaudacion": recaudacion,
            "prioritarios": prioritarios,
        }