from modelos.clinica_config import ClinicaConfig
from modelos.paciente_turno import PacienteTurno
from servicios.gestor_turnos import GestorTurnos
import math


class MenuConsola:
    """Interfaz de consola para interacción con el usuario y validación de entradas."""

    def __init__(self, gestor: GestorTurnos, config: ClinicaConfig) -> None:
        self.__gestor = gestor
        self.__config = config

    def iniciar(self) -> None:
        while True:
            print("\n=== SISTEMA DE TURNOS - CLÍNICA SALUD INTEGRAL ===")
            print("1. Registrar nuevo turno")
            print("2. Visualizar todos los turnos")
            print("3. Consultar por cédula o especialidad")
            print("4. Mostrar matriz de disponibilidad y reporte resumen")
            print("5. Salir")

            try:
                opcion = int(input("Seleccione una opción (1-5): ").strip())
            except ValueError:
                print("[ERROR] Opción inválida. Debe ingresar un número entero entre 1 y 5.")
                continue

            if opcion < 1 or opcion > 5:
                print("[ERROR] Opción fuera de rango. Elija entre 1 y 5.")
                continue

            try:
                if opcion == 1:
                    self.__flujo_registrar()
                elif opcion == 2:
                    self.__mostrar_todos()
                elif opcion == 3:
                    self.__flujo_consultar()
                elif opcion == 4:
                    self.__mostrar_reporte_resumen()
                elif opcion == 5:
                    print("Saliendo del sistema...")
                    break
            except (OverflowError, ValueError, TypeError, IndexError) as ex:
                print(f"[EXCEPCIÓN CONTROLADA] {ex}")

    def __flujo_registrar(self) -> None:
        print("\n--- NUEVO REGISTRO DE TURNO ---")

        while True:
            cedula = input("Cédula (10 dígitos): ").strip()
            if len(cedula) == 10 and cedula.isdigit():
                break
            print("[ERROR] La cédula debe tener exactamente 10 dígitos numéricos.")

        while True:
            nombres = input("Nombres completos del paciente: ").strip()
            if nombres:
                break
            print("[ERROR] El nombre no puede quedar vacío.")

        while True:
            try:
                edad = int(input("Edad (0 - 120): ").strip())
                if 0 <= edad <= 120:
                    break
                print("[ERROR] Ingrese una edad válida entre 0 y 120 años.")
            except ValueError:
                print("[ERROR] Debe ingresar un número entero para la edad.")

        while True:
            especialidad = input("Especialidad (ej. Medicina General, Pediatría, Cardiología): ").strip()
            if especialidad:
                break
            print("[ERROR] Debe ingresar una especialidad.")

        while True:
            consultorio = input("Consultorio asignado (A, B o C): ").strip().upper()
            if len(consultorio) == 1 and consultorio in ("A", "B", "C"):
                break
            print("[ERROR] Ingrese solo un carácter válido: A, B o C.")

        while True:
            print("Días: 0=Lunes, 1=Martes, 2=Miércoles, 3=Jueves, 4=Viernes")
            try:
                dia_idx = int(input("Seleccione el número del día (0-4): ").strip())
                if 0 <= dia_idx < len(self.__config.dias_semana):
                    break
                print("[ERROR] Día inválido. Seleccione un número entre 0 y 4.")
            except ValueError:
                print("[ERROR] Debe ingresar un número entero.")

        while True:
            print("Horarios: 0=08:00, 1=09:00, 2=10:00, 3=11:00")
            try:
                hora_idx = int(input("Seleccione el número de horario (0-3): ").strip())
                if 0 <= hora_idx < len(self.__config.horarios):
                    break
                print("[ERROR] Horario inválido. Seleccione un número entre 0 y 3.")
            except ValueError:
                print("[ERROR] Debe ingresar un número entero.")

        while True:
            resp = input("¿Requiere atención prioritaria? (S/N): ").strip().upper()
            if resp == "S":
                prioritaria = True
                break
            if resp == "N":
                prioritaria = False
                break
            print("[ERROR] Responda únicamente con 'S' (Sí) o 'N' (No).")

        sugerido = self.__config.tarifa_base * 0.80 if prioritaria else self.__config.tarifa_base
        while True:
            try:
                valor = float(input(f"Valor de consulta en USD (sugerido ${sugerido:.2f}): ").strip())
                if valor > 0 and math.isfinite(valor):
                    break
                print("[ERROR] Ingrese un monto numérico mayor a 0 y finito.")
            except ValueError:
                print("[ERROR] Debe ingresar un valor numérico válido (ej. 25.00).")

        turno = PacienteTurno(
            cedula=cedula,
            nombres=nombres,
            edad=edad,
            especialidad=especialidad,
            consultorio=consultorio,
            dia_index=dia_idx,
            hora_index=hora_idx,
            valor_consulta=valor,
            atencion_prioritaria=prioritaria,
        )

        if self.__gestor.registrar_turno(turno):
            print("[OK] Turno registrado exitosamente y horario bloqueado en la matriz.")
        else:
            print("[AVISO] Ese día y horario ya están OCUPADOS. Revise la opción 4 para ver espacios libres.")

    def __mostrar_todos(self) -> None:
        if self.__gestor.total_registrados == 0:
            print("\nNo hay turnos registrados todavía.")
            return

        print("\n--- LISTADO DE TURNOS REGISTRADOS ---")
        for i in range(self.__gestor.total_registrados):
            t = self.__gestor.turnos[i]
            if t is not None:
                prioridad = "SÍ (Prioritario)" if t.atencion_prioritaria else "No"
                dia_txt = self.__config.dias_semana[t.dia_index]
                hora_txt = self.__config.horarios[t.hora_index]
                print(
                    f"{i + 1}. Cédula: {t.cedula} | Paciente: {t.nombres} ({t.edad} años) | "
                    f"Esp: {t.especialidad} | Cons: {t.consultorio} | "
                    f"Fecha: {dia_txt} {hora_txt} | "
                    f"Valor: ${t.valor_consulta:.2f} | Prioridad: {prioridad}"
                )

    def __flujo_consultar(self) -> None:
        criterio = input("Ingrese cédula o especialidad a buscar: ").strip()
        if not criterio:
            print("[ERROR] El criterio de búsqueda no puede estar vacío.")
            return

        resultados = self.__gestor.buscar_por_criterio(criterio)
        print(f"\n--- RESULTADOS PARA: '{criterio}' ---")
        if not resultados:
            print("No se encontraron turnos con esa cédula o especialidad.")
            return

        for t in resultados:
            dia_txt = self.__config.dias_semana[t.dia_index]
            hora_txt = self.__config.horarios[t.hora_index]
            print(
                f"- {t.nombres} (CI: {t.cedula}) | "
                f"{t.especialidad} | {dia_txt} {hora_txt} | Cons: {t.consultorio}"
            )

    def __mostrar_reporte_resumen(self) -> None:
        print("\n" + "=" * 69)
        print("         MATRIZ DE DISPONIBILIDAD DE TURNOS (DÍA vs HORA)         ")
        print("=" * 69)
        encabezado = f"{'DÍA / HORA':<14}" + "".join(f"{h:<13}" for h in self.__config.horarios)
        print(encabezado)
        print("-" * 69)

        matriz = self.__gestor.disponibilidad
        for i in range(len(matriz)):
            fila_str = f"{self.__config.dias_semana[i]:<14}"
            for j in range(len(matriz[0])):
                fila_str += f"{'[ LIBRE ]':<13}" if matriz[i][j] else f"{'[OCUPADO]':<13}"
            print(fila_str)

        stats = self.__gestor.obtener_estadisticas()
        print("-" * 69)
        print(
            f"Turnos ocupados: {stats['ocupados']} | Turnos libres: {stats['libres']} | "
            f"Ocupación: {stats['porcentaje']:.1f}%"
        )
        print(
            f"Pacientes con atención prioritaria: {stats['prioritarios']} | "
            f"Recaudación estimada: ${stats['recaudacion']:.2f}"
        )
        print("=" * 69)