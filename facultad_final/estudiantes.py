class Estudiante:
    contador_id = 1

    def __init__(self, nombre, apellido, matricula, carrera):
        self.id = Estudiante.contador_id
        Estudiante.contador_id += 1

        self.nombre = nombre
        self.apellido = apellido
        self.matricula = matricula
        self.carrera = carrera
        self.cursos = []

    def inscribirse(self, curso):
        self.cursos.append(curso)
    
    def bajarse(self, curso):
        self.cursos.remove(curso)

    def __str__(self):
        return f"{self.id} - {self.nombre} {self.apellido}"


