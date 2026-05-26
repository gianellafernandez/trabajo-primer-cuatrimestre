class Curso:
    def __init__(self, nombre, codigo, profesor, max_estudiantes):
        self.nombre = nombre
        self.codigo = codigo
        self.profesor = profesor
        self.max_estudiantes = max_estudiantes
        self.estudiantes_inscriptos = []

    def cupos_disponibles(self):
        return self.max_estudiantes - len(self.estudiantes_inscriptos)

    def hay_cupo(self):
        return self.cupos_disponibles() > 0
    
    def obtener_estudiante(self, matricula):
        for e in self.estudiantes_inscriptos:
            if e.matricula == matricula:
                return e
        return None

    def agregar_estudiante(self, estudiante):
        self.estudiantes_inscriptos.append(estudiante)

    def eliminar_estudiante(self, estudiante):
        self.estudiantes_inscriptos.remove(estudiante)

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"