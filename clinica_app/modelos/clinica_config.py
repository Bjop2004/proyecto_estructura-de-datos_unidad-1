class ClinicaConfig:
    """Clase POO que encapsula la configuración base de horarios y tarifas."""

    def __init__(self, tarifa_inicial: float) -> None:
        self.__dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
        self.__horarios = ["08:00", "09:00", "10:00", "11:00"]
        self.tarifa_base = tarifa_inicial

    @property
    def dias_semana(self) -> list[str]:
        return self.__dias_semana.copy()

    @property
    def horarios(self) -> list[str]:
        return self.__horarios.copy()

    @property
    def tarifa_base(self) -> float:
        return self.__tarifa_base

    @tarifa_base.setter
    def tarifa_base(self, valor: float) -> None:
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("La tarifa base debe ser un número.")
        if valor <= 0 or valor != valor or valor in (float("inf"), float("-inf")):
            raise ValueError("La tarifa base debe ser mayor a 0.")
        self.__tarifa_base = valor