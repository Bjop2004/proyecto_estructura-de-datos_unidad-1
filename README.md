# Clínica Turnos App — Guía de Prácticas #01: Estructuras de Datos

Aplicación de consola desarrollada en Python bajo arquitectura modular y Programación Orientada a Objetos para la gestión semanal de turnos médicos de una clínica. 

---

## 📌 Propósito de la Práctica

Demostrar la identificación, encapsulamiento y manipulación de tipos de datos primitivos y estructurados (registros, vectores de tamaño fijo y matrices bidimensionales) en la resolución de un problema real de agendamiento clínico.

### **Componentes y Operaciones Implementadas:**
1. **Registro Inmutable (`@dataclass(frozen=True)`)**: Modela la entidad `PacienteTurno` agrupando cédula, nombres, edad, especialidad, consultorio (`char`), índices de día/hora, valor de consulta (`float`) y atención prioritaria (`bool`).
2. **Vector de Capacidad Fija (`[None] * 20`)**: Almacena de forma secuencial los turnos confirmados controlando el límite máximo semanal sin crecimiento dinámico.
3. **Matriz Bidimensional (`5 x 4`)**: Cruza los 5 días laborables (Lunes a Viernes) con los 4 horarios diarios (`08:00` a `11:00`) para validar disponibilidad en tiempo real y evitar cruces de citas.
4. **Validación y Control de Excepciones**: Verifica datos en el modelo y en el gestor, además de controlar entradas mediante conversiones explícitas (`int()`, `float()`) y bloques `try/except`.

---

## 🔒 Encapsulamiento y Reglas de Negocio

- **Atributos Privados (`__`) y Propiedades (`@property`)**: Protegen la integridad de los arreglos internos, tarifas base y contadores de registros en `ClinicaConfig` y `GestorTurnos`.
- **Protección de Copias**: Las propiedades devuelven copias de las listas y matrices, evitando que modificaciones externas alteren el estado interno.
- **Validación de Datos**: `PacienteTurno` valida cédula, nombre, edad, especialidad, consultorio, índices y valor de consulta.
- **Validación de Índices**: `GestorTurnos` impide registrar días o horarios fuera del rango permitido.
- **Control de Disponibilidad**: Antes de insertar un registro en el vector, el servicio verifica que la celda `disponibilidad[dia][hora]` esté libre; si está ocupada, rechaza el cruce.
- **Atención Prioritaria**: Aplica una tarifa sugerida con descuento del 20% y contabiliza los casos prioritarios en el reporte resumen.

---

## 📁 Estructura del Proyecto

```text
clinica_turnos_app/
├── modelos/
│   ├── __init__.py
│   ├── paciente_turno.py    # Registro inmutable PacienteTurno (@dataclass)
│   └── clinica_config.py    # Modelo ClinicaConfig (días, horarios y tarifas)
├── servicios/
│   ├── __init__.py
│   └── gestor_turnos.py     # Lógica de negocio, vector fijo y matriz 5x4
├── ui/
│   ├── __init__.py
│   └── menu_consola.py      # Interfaz de menú, validaciones y reporte tabular
├── main.py                  # Punto de entrada de la aplicación
├── test_validaciones.py     # Pruebas básicas de índices y protección de datos
├── README.md                # Documentación técnica
└── .gitignore               # Archivos temporales ignorados
```

---

## ▶️ Ejecución

Desde la carpeta del proyecto `clinica_app`, ejecutar:

```powershell
python main.py
```

Para ejecutar las pruebas básicas:

```powershell
python test_validaciones.py
```

---

## 🧪 Funciones Disponibles

El menú permite:

1. Registrar un nuevo turno.
2. Visualizar todos los turnos registrados.
3. Buscar turnos por cédula o especialidad.
4. Mostrar la matriz de disponibilidad y las estadísticas.
5. Salir del programa.