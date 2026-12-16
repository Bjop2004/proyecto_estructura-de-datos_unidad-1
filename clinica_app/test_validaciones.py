from modelos.clinica_config import ClinicaConfig
from modelos.paciente_turno import PacienteTurno
from servicios.gestor_turnos import GestorTurnos


def crear_turno(dia_index: int = 0, hora_index: int = 0) -> PacienteTurno:
    return PacienteTurno(
        cedula="1234567890",
        nombres="Ana",
        edad=30,
        especialidad="General",
        consultorio="A",
        dia_index=dia_index,
        hora_index=hora_index,
        valor_consulta=25.0,
        atencion_prioritaria=False,
    )


def main() -> None:
    config = ClinicaConfig(25)
    gestor = GestorTurnos(config)

    dias = config.dias_semana
    dias.clear()
    assert len(config.dias_semana) == 5

    turno_invalido = crear_turno(dia_index=5)
    try:
        gestor.registrar_turno(turno_invalido)
        raise AssertionError("Índice fuera de rango aceptado")
    except ValueError:
        pass

    assert gestor.registrar_turno(crear_turno())
    disponibilidad = gestor.disponibilidad
    disponibilidad[0][0] = True
    assert gestor.disponibilidad[0][0] is False

    print("Pruebas básicas: OK")


if __name__ == "__main__":
    main()
