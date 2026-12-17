# Sistema de Turnos de Pacientes para una Clínica

Aplicación desarrollada en Python para la Guía de Prácticas #01 de la asignatura **Estructura de Datos** (Unidad I: Tipos de datos) de la Universidad Estatal Amazónica. El programa gestiona turnos clínicos aplicando programación orientada a objetos, vectores (listas), una matriz bidimensional de disponibilidad por día y horario, validación de entradas y control de errores.

## Estructura del proyecto

```text
turnos_clinica_ape/
├── modelos/
│   ├── __init__.py
│   └── turno.py
├── servicios/
│   ├── __init__.py
│   └── clinica_servicio.py
├── main.py
└── README.md

modelos/turno.py: Define la clase Turno con atributos encapsulados, validación de datos, conversión de tipos (int, float, bool) y control de excepciones.

servicios/clinica_servicio.py: Define la clase ClinicaServicio con listas usadas como vectores, especialidades y tarifas predefinidas, consultas por criterio y la matriz de disponibilidad por día y horario.

main.py: Contiene el menú interactivo en consola y la lectura validada de entradas del usuario.

Cómo ejecutar el programa
Abre una terminal dentro de la carpeta raíz del proyecto (turnos_clinica_ape).
Ejecuta el archivo principal:
python main.py

Funciones del menú
Registrar turno: Solicita los datos del paciente, permite elegir una especialidad predefinida con su tarifa asignada, valida el día, la hora y la disponibilidad del cupo, y actualiza el registro y la matriz.

Visualizar turnos: Muestra todos los turnos registrados hasta el momento.

Consultar por un criterio: Permite buscar turnos por cédula, especialidad, día o atención prioritaria.

Mostrar reporte de resumen: Imprime la tabla de disponibilidad por día y horario junto con el conteo de franjas libres y ocupadas.

Salir: Cierra la aplicación.