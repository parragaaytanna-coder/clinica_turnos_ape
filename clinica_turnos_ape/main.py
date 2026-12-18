from modelos.turno import Turno
from servicios.clinica_servicio import ClinicaServicio


def leer_entero_positivo(mensaje: str, minimo: int = 0, maximo: int | None = None) -> int:
    while True:
        entrada = input(mensaje).strip()
        try:
            numero = int(entrada)
            if numero < minimo:
                print(f"Error: el valor debe ser mayor o igual que {minimo}.")
                continue
            if maximo is not None and numero > maximo:
                print(f"Error: el valor debe ser menor o igual que {maximo}.")
                continue
            return numero
        except ValueError:
            print("Error: ingrese un número entero válido.")


def leer_booleano(mensaje: str) -> bool:
    afirmativos = {"s", "si", "sí", "true", "1"}
    negativos = {"n", "no", "false", "0"}
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta in afirmativos:
            return True
        if respuesta in negativos:
            return False
        print("Error: responda con 's' o 'n' (sí o no).")


def leer_texto_no_vacio(mensaje: str) -> str:
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Error: este campo no puede quedar vacío.")

def leer_solo_letras(mensaje: str) -> str:
    while True:
        texto = " ".join(input(mensaje).strip().split())
        if not texto:
            print("Error: este campo no puede quedar vacío.")
            continue
        if all(caracter.isalpha() or caracter.isspace() for caracter in texto):
            return texto
        print("Error: ingrese solo letras y espacios (sin números ni símbolos).")

def leer_especialidad_predefinida(servicio: ClinicaServicio) -> str:
    especialidades = servicio.especialidades
    print("Especialidades disponibles:")
    for idx, esp in enumerate(especialidades, start=1):
        tarifa = servicio.obtener_valor_consulta(esp)
        print(f"  {idx}. {esp} (${tarifa:.2f})")

    while True:
        seleccion = input("Elija una especialidad (número o nombre): ").strip()
        if not seleccion:
            print("Error: debe seleccionar una especialidad.")
            continue

        if seleccion.isdigit():
            indice = int(seleccion) - 1
            if 0 <= indice < len(especialidades):
                return especialidades[indice]
            print(f"Error: elija un número entre 1 y {len(especialidades)}.")
            continue

        try:
            return servicio.normalizar_especialidad(seleccion)
        except ValueError as exc:
            print(f"Error: {exc}")


def opcion_registrar_turno(servicio: ClinicaServicio) -> None:
    print("\n--- Registrar nuevo turno ---")
    print("Días disponibles:", ", ".join(servicio.dias))
    print("Horarios disponibles:", ", ".join(servicio.horarios))

    cedula = leer_texto_no_vacio("Cédula del paciente: ")
    nombres = leer_solo_letras("Nombres y apellidos: ")
    edad = leer_entero_positivo("Edad (años): ", minimo=0, maximo=120)
    especialidad = leer_especialidad_predefinida(servicio)
    dia = leer_texto_no_vacio("Día del turno: ")
    hora = leer_texto_no_vacio("Hora del turno (ej. 08:00): ")
    valor_consulta = float(servicio.obtener_valor_consulta(especialidad))
    print(f"Valor predefinido de la consulta: ${valor_consulta:.2f}")
    prioritaria = leer_booleano("¿Requiere atención prioritaria? (s/n): ")

    try:
        nuevo_turno = Turno(
            cedula=cedula,
            nombres=nombres,
            edad=edad,
            especialidad=especialidad,
            dia=dia,
            hora=hora,
            valor_consulta=valor_consulta,
            atencion_prioritaria=prioritaria,
        )
        servicio.registrar_turno(nuevo_turno)
        print("Turno registrado con éxito.")
    except (ValueError, TypeError) as exc:
        print(f"No se pudo registrar el turno: {exc}")


def opcion_visualizar_turnos(servicio: ClinicaServicio) -> None:
    print("\n--- Turnos registrados ---")
    turnos = servicio.obtener_todos_los_turnos()
    if not turnos:
        print("No hay turnos registrados todavía.")
        return

    for indice, turno in enumerate(turnos, start=1):
        print(f"{indice}. {turno}")


def opcion_consultar_por_criterio(servicio: ClinicaServicio) -> None:
    print("\n--- Consultar turnos por criterio ---")
    print("Criterios disponibles: cedula, especialidad, dia, prioridad")
    criterio = leer_texto_no_vacio("Ingrese el criterio: ")
    valor = leer_texto_no_vacio("Ingrese el valor a buscar: ")

    try:
        encontrados = servicio.consultar_por_criterio(criterio, valor)
        if not encontrados:
            print("No se encontraron turnos que coincidan con la consulta.")
            return

        print(f"Se encontraron {len(encontrados)} turno(s):")
        for turno in encontrados:
            print(f"- {turno}")
    except ValueError as exc:
        print(f"Error en la consulta: {exc}")


def opcion_reporte_resumen(servicio: ClinicaServicio) -> None:
    print()
    print(servicio.generar_reporte_disponibilidad())


def mostrar_menu() -> None:
    print("\n=== SISTEMA DE TURNOS DE CLÍNICA ===")
    print("1. Registrar turno")
    print("2. Visualizar turnos")
    print("3. Consultar por un criterio")
    print("4. Mostrar reporte de resumen")
    print("5. Salir")


def main() -> None:
    servicio = ClinicaServicio()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ").strip()

        if opcion == "1":
            opcion_registrar_turno(servicio)
        elif opcion == "2":
            opcion_visualizar_turnos(servicio)
        elif opcion == "3":
            opcion_consultar_por_criterio(servicio)
        elif opcion == "4":
            opcion_reporte_resumen(servicio)
        elif opcion == "5":
            print("Saliendo del sistema. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Elija un número del 1 al 5.")


if __name__ == "__main__":
    main()
