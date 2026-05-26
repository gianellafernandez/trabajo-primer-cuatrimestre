from facultad import Facultad
from ui import linea, titulo, ok, error

def main():
    facultad = Facultad()

    while True:
        print()
        titulo("SISTEMA DE GESTIÓN DE FACULTAD")
        print("  1. Agregar estudiante")
        print("  2. Agregar curso")
        print("  3. Inscribir a curso")
        print("  4. Dar baja de curso")
        print("  5. Estado de estudiantes")
        print("  6. Estado de cursos")
        print("  7. Salir")
        linea()

        try:
            opcion = int(input("  Opción: "))
            print()

            if opcion == 1:
                titulo("AGREGAR ESTUDIANTE")
                nombre    = input("  Nombre:    ")
                apellido  = input("  Apellido:  ")
                matricula = input("  Matrícula: ")
                carrera   = input("  Carrera:   ")
                facultad.registrar_estudiante(nombre, apellido, matricula, carrera)
                print()
                ok("Estudiante registrado exitosamente.")

            elif opcion == 2:
                titulo("AGREGAR CURSO")
                nombre   = input("  Nombre:   ")
                codigo   = input("  Código:   ")
                profesor = input("  Profesor: ")
                cupos    = int(input("  Cupos:    "))
                facultad.registrar_curso(nombre, codigo, profesor, cupos)
                print()
                ok("Curso registrado exitosamente.")

            elif opcion == 3:
                titulo("INSCRIBIR A CURSO")
                matricula = input("  Matrícula del estudiante: ")
                codigo    = input("  Código del curso:         ")
                facultad.inscribir(matricula, codigo)
                print()
                ok("Estudiante inscripto correctamente.")

            elif opcion == 4:
                titulo("BAJA DE CURSO")
                matricula = input("  Matrícula del estudiante: ")
                codigo    = input("  Código del curso:         ")
                facultad.dar_baja(matricula, codigo)
                print()
                ok("Estudiante dado de baja correctamente.")

            elif opcion == 5:
                titulo("ESTADO DE ESTUDIANTES")
                estudiantes = facultad.listar_estudiantes()
                if not estudiantes:
                    print("  No hay estudiantes registrados.")
                for e in estudiantes:
                    cursos_str = ", ".join(c.nombre for c in e.cursos) if e.cursos else "Sin cursos"
                    print(f"  {e.nombre} {e.apellido}  |  {e.matricula}  |  {e.carrera}")
                    print(f"  Cursos: {cursos_str}")
                    print()

            elif opcion == 6:
                titulo("ESTADO DE CURSOS")
                cursos = facultad.listar_cursos()
                if not cursos:
                    print("  No hay cursos registrados.")
                for c in cursos:
                    inscriptos        = len(c.estudiantes_inscriptos)
                    cupos_disponibles = c.max_estudiantes - inscriptos
                    print(f"  [{c.codigo}] {c.nombre}  |  {c.profesor}")
                    print(f"  Inscriptos: {inscriptos}/{c.max_estudiantes}  —  Disponibles: {cupos_disponibles}")
                    print()

            elif opcion == 7:
                print("  Hasta luego.")
                linea()
                break

        except ValueError as e:
            print()
            error(str(e))

        except Exception as e:
            print()
            error(f"Ocurrió un error: {e}")

        print()
        input("  Presione Enter para continuar...")

main()