class Turno:
    """Representa el registro de un turno clínico con atributos encapsulados."""

    def __init__(
        self,
        cedula: str,
        nombres: str,
        edad: int,
        especialidad: str,
        dia: str,
        hora: str,
        valor_consulta: float,
        atencion_prioritaria: bool,
    ) -> None:
        self.cedula = cedula
        self.nombres = nombres
        self.edad = edad
        self.especialidad = especialidad
        self.dia = dia
        self.hora = hora
        self.valor_consulta = valor_consulta
        self.atencion_prioritaria = atencion_prioritaria

    @property
    def cedula(self) -> str:
        return self._cedula

    @cedula.setter
    def cedula(self, valor: str) -> None:
        limpio = str(valor).strip()
        if not limpio:
            raise ValueError("La cédula no puede estar vacía.")
        self._cedula = limpio

    @property
    def nombres(self) -> str:
        return self._nombres

    @nombres.setter
    def nombres(self, valor: str) -> None:
        limpio = " ".join(str(valor).strip().split())
        if not limpio:
            raise ValueError("Los nombres del paciente no pueden estar vacíos.")
        if not all(caracter.isalpha() or caracter.isspace() for caracter in limpio):
            raise ValueError("Los nombres del paciente solo pueden contener letras y espacios.")
        self._nombres = limpio

    @property
    def edad(self) -> int:
        return self._edad

    @edad.setter
    def edad(self, valor: int) -> None:
        if isinstance(valor, bool):
            raise TypeError("La edad debe ser un número entero, no un booleano.")
        edad_entera = int(valor)
        if edad_entera < 0 or edad_entera > 120:
            raise ValueError("La edad debe estar entre 0 y 120 años.")
        self._edad = edad_entera

    @property
    def especialidad(self) -> str:
        return self._especialidad

    @especialidad.setter
    def especialidad(self, valor: str) -> None:
        limpio = " ".join(str(valor).strip().split())
        if not limpio:
            raise ValueError("La especialidad médica no puede estar vacía.")
        self._especialidad = limpio

    @property
    def dia(self) -> str:
        return self._dia

    @dia.setter
    def dia(self, valor: str) -> None:
        limpio = str(valor).strip().capitalize()
        if not limpio:
            raise ValueError("El día del turno no puede estar vacío.")
        self._dia = limpio

    @property
    def hora(self) -> str:
        return self._hora

    @hora.setter
    def hora(self, valor: str) -> None:
        limpio = str(valor).strip()
        if not limpio:
            raise ValueError("La hora del turno no puede estar vacía.")
        self._hora = limpio

    @property
    def valor_consulta(self) -> float:
        return self._valor_consulta

    @valor_consulta.setter
    def valor_consulta(self, valor: float) -> None:
        if isinstance(valor, bool):
            raise TypeError("El valor de la consulta debe ser numérico.")
        monto = float(valor)
        if monto < 0:
            raise ValueError("El valor de la consulta no puede ser negativo.")
        self._valor_consulta = round(monto, 2)

    @property
    def atencion_prioritaria(self) -> bool:
        return self._atencion_prioritaria

    @atencion_prioritaria.setter
    def atencion_prioritaria(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise TypeError("La atención prioritaria debe ser un valor lógico (True/False).")
        self._atencion_prioritaria = valor

    def __str__(self) -> str:
        prioridad = "Sí" if self._atencion_prioritaria else "No"
        return (
            f"Cédula: {self._cedula} | Paciente: {self._nombres} | Edad: {self._edad} | "
            f"Especialidad: {self._especialidad} | {self._dia} {self._hora} | "
            f"Valor: ${self._valor_consulta:.2f} | Prioritaria: {prioridad}"
        )
