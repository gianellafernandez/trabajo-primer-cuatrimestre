from estudiantes import Estudiante
from cursos import Curso

class Facultad:
    def __init__(self):
        self.estudiantes= []
        self.cursos= []

    # * Métodos de estudiantes

    def registrar_estudiante(self, nombre, apellido, matricula, carrera): 
        for e in self.estudiantes:
            if e.matricula == matricula:
                raise ValueError(f"Ya existe un estudiante con matrícula '{matricula}'.")
            
        estudiante = Estudiante(nombre, apellido, matricula, carrera)
        self.estudiantes.append(estudiante)

    def obtener_estudiante(self, matricula):
        for e in self.estudiantes:
            if e.matricula == matricula:
                return e
        return None
    
    def listar_estudiantes(self):
        return self.estudiantes

    # * Métodos de cursos

    def registrar_curso(self, nombre, codigo, profesor, cupos):
        for c in self.cursos:
            if c.codigo == codigo:
                raise ValueError(f"Ya existe un curso con el código '{codigo}'.")

        curso = Curso(nombre, codigo, profesor, cupos)
        self.cursos.append(curso)

    def obtener_curso(self, codigo):
        for c in self.cursos:
            if c.codigo == codigo:
                return c
        return None
    
    def listar_cursos(self):
        return self.cursos
    
    # * Inscripciones

    def inscribir(self, matricula, codigo):
        estudiante_encontrado = self.obtener_estudiante(matricula)
        if not estudiante_encontrado:
            raise ValueError(f"No existe un estudiante con la matrícula: {matricula}")
        
        curso_encontrado = self.obtener_curso(codigo)
        if not curso_encontrado:
            raise ValueError(f"No existe un curso con el código: {codigo}")

        if not curso_encontrado.hay_cupo():
            raise ValueError(f"El curso {curso_encontrado.nombre} no tiene cupos disponibles")
        
        if curso_encontrado.obtener_estudiante(matricula) != None:
            raise ValueError(f"El estudiante {estudiante_encontrado.nombre} ya está inscripto en este curso.")
        
        curso_encontrado.agregar_estudiante(estudiante_encontrado)
        estudiante_encontrado.inscribirse(curso_encontrado)

    def dar_baja(self, matricula, codigo):
        estudiante_encontrado = self.obtener_estudiante(matricula)
        if not estudiante_encontrado:
            raise ValueError(f"No existe un estudiante con la matrícula: {matricula}")

        curso_encontrado = self.obtener_curso(codigo)
        if not curso_encontrado:
            raise ValueError(f"No existe un curso con el código: {codigo}")
        
        if curso_encontrado not in estudiante_encontrado.cursos:
            raise ValueError(f"El estudiante '{estudiante_encontrado.nombre}' no está inscripto en '{curso_encontrado.nombre}'")

        curso_encontrado.estudiantes_inscriptos.remove(estudiante_encontrado)
        estudiante_encontrado.bajarse(curso_encontrado)