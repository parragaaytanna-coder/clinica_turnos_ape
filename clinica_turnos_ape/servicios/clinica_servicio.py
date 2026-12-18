from modelos.turno import Turno


class ClinicaServicio:
    """Gestiona los turnos clínicos usando vectores y una matriz bidimensional."""

    def __init__(self, dias: list[str] | None = None, horarios: list[str] | None = None) -> None:
        dias_base = dias if dias is not None else ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]
        horarios_base = horarios if horarios is not None else ["08:00", "09:00", "10:00", "11:00", "14:00", "15:00"]

        self._dias: list[str] = [str(d).strip().capitalize() for d in dias_base]
        self._horarios: list[str] = [str(h).strip() for h in horarios_base]
        self._especialidades: list[str] = [
            "Medicina general",
            "Pediatria",
            "Odontologia",
            "Ginecologia",
        ]
        self._tarifas_especialidad: list[float] = [20.0, 25.0, 30.0, 35.0]
        self._turnos: list[Turno] = []
        self._matriz_disponibilidad: list[list[str]] = self._crear_matriz_inicial()

    def _crear_matriz_inicial(self) -> list[list[str]]:
        """Crea la matriz [días x horarios] con estado 'Libre'."""
        matriz: list[list[str]] = []
        for _ in self._dias:
            fila: list[str] = []
            for _ in self._horarios:
                fila.append("Libre")
            matriz.append(fila)
        return matriz

    @property
    def dias(self) -> list[str]:
        return list(self._dias)

    @property
    def horarios(self) -> list[str]:
        return list(self._horarios)

    @property
    def especialidades(self) -> list[str]:
        return list(self._especialidades)

    @property
    def turnos(self) -> list[Turno]:
        return list(self._turnos)

    @property
    def matriz_disponibilidad(self) -> list[list[str]]:
        return [list(fila) for fila in self._matriz_disponibilidad]

    def normalizar_especialidad(self, especialidad: str) -> str:
        """Valida que la especialidad pertenezca al catálogo predefinido."""
        limpia = " ".join(str(especialidad).strip().split()).lower()
        for esp in self._especialidades:
            if esp.lower() == limpia:
                return esp
        raise ValueError(
            f"Especialidad no válida '{especialidad}'. Disponibles: {', '.join(self._especialidades)}."
        )

    def obtener_valor_consulta(self, especialidad: str) -> float:
        """Devuelve el valor predefinido (float) de una especialidad válida."""
        esp_valida = self.normalizar_especialidad(especialidad)
        indice = self._especialidades.index(esp_valida)
        return float(self._tarifas_especialidad[indice])

    def _buscar_indices_agenda(self, dia: str, hora: str) -> tuple[int, int]:
        dia_limpio = str(dia).strip().capitalize()
        hora_limpia = str(hora).strip()

        if dia_limpio not in self._dias:
            raise ValueError(f"Día no válido '{dia_limpio}'. Días disponibles: {', '.join(self._dias)}.")
        if hora_limpia not in self._horarios:
            raise ValueError(f"Hora no válida '{hora_limpia}'. Horarios disponibles: {', '.join(self._horarios)}.")

        idx_dia = self._dias.index(dia_limpio)
        idx_hora = self._horarios.index(hora_limpia)
        return idx_dia, idx_hora

    def registrar_turno(self, turno: Turno) -> None:
        if not isinstance(turno, Turno):
            raise TypeError("Solo se pueden registrar objetos de tipo Turno.")

        esp_valida = self.normalizar_especialidad(turno.especialidad)
        turno.especialidad = esp_valida

        idx_dia, idx_hora = self._buscar_indices_agenda(turno.dia, turno.hora)
        if self._matriz_disponibilidad[idx_dia][idx_hora] != "Libre":
            raise ValueError(f"El horario {turno.dia} a las {turno.hora} ya está ocupado.")

        self._turnos.append(turno)
        etiqueta = f"Ocupado ({turno.cedula})"
        self._matriz_disponibilidad[idx_dia][idx_hora] = etiqueta

    def obtener_todos_los_turnos(self) -> list[Turno]:
        return list(self._turnos)

    def consultar_por_criterio(self, criterio: str, valor: str) -> list[Turno]:
        clave = criterio.strip().lower()
        buscado = valor.strip().lower()
        resultados: list[Turno] = []

        if not buscado:
            raise ValueError("El valor de búsqueda no puede estar vacío.")

        for turno in self._turnos:
            if clave == "cedula" and turno.cedula.lower() == buscado:
                resultados.append(turno)
            elif clave == "especialidad" and turno.especialidad.lower() == buscado:
                resultados.append(turno)
            elif clave == "dia" and turno.dia.lower() == buscado:
                resultados.append(turno)
            elif clave == "prioridad":
                if buscado in ("s", "si", "sí", "true", "1", "prioritario", "prioritaria"):
                    esperado = True
                elif buscado in ("n", "no", "false", "0"):
                    esperado = False
                else:
                    raise ValueError("Para 'prioridad' ingrese 's' (sí) o 'n' (no).")
                if turno.atencion_prioritaria == esperado:
                    resultados.append(turno)

        if clave not in ("cedula", "especialidad", "dia", "prioridad"):
            raise ValueError("Criterio no válido. Use: cedula, especialidad, dia o prioridad.")

        return resultados

    def generar_reporte_disponibilidad(self) -> str:
        """Construye un reporte tabular de disponibilidad por día y horario desde la matriz."""
        lineas: list[str] = []
        lineas.append("=== REPORTE DE DISPONIBILIDAD DE TURNOS (DÍA Y HORARIO) ===")
        encabezado = "Día/Hora".ljust(12) + "".join(h.ljust(18) for h in self._horarios)
        lineas.append(encabezado)
        lineas.append("-" * len(encabezado))

        libres = 0
        ocupados = 0

        for i in range(len(self._dias)):
            fila_texto = self._dias[i].ljust(12)
            for j in range(len(self._horarios)):
                estado = self._matriz_disponibilidad[i][j]
                if estado == "Libre":
                    libres += 1
                    celda = "Libre"
                else:
                    ocupados += 1
                    celda = "Ocupado"
                fila_texto += celda.ljust(18)
            lineas.append(fila_texto)

        lineas.append("-" * len(encabezado))
        lineas.append(f"Total franjas libres: {libres} | Total franjas ocupadas: {ocupados}")
        return "\n".join(lineas)
