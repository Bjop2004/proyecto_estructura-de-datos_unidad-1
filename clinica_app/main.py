from modelos.clinica_config import ClinicaConfig
from modelos.paciente_turno import PacienteTurno
from servicios.gestor_turnos import GestorTurnos
from ui.menu_consola import MenuConsola


def main() -> None:
    config = ClinicaConfig(25.00)
    gestor = GestorTurnos(config)

    # Precarga de 2 turnos de ejemplo
    gestor.registrar_turno(
        PacienteTurno("1723456789", "María Gómez", 68, "Cardiología", "A", 0, 1, 20.00, True)
    )
    gestor.registrar_turno(
        PacienteTurno("0503214567", "Carlos Pérez", 34, "Medicina General", "B", 2, 0, 25.00, False)
    )

    app = MenuConsola(gestor, config)
    app.iniciar()


if __name__ == "__main__":
    main()