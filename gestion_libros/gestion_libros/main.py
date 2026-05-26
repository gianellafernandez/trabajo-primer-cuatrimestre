from libros import Libro
from miembros import Miembro
from biblioteca import Biblioteca

def main():
    biblioteca = Biblioteca()
    
    
    while True:
        
        print("Sistema de Gestión de Libros:")
        print("1. Agregar Libro")
        print("2. Agregar Miembro")
        print("3. Mostrar Libros ")
        print("4. Mostrar Miembros")
        print("5. Prestar Libro")
        print("6. Devolver Libro")
        print("7. Consultar estado de los Libros")
        print("8. Consultar estado de los Miembros")
        print("9. Salir")
        
        try: 

            opcion = int(input("Seleccione una opción: "))
            
            if opcion == 1:
                titulo = input("Ingrese el titulo del libro:")
                autor = input("Ingrese el autor del libro:")
                isbn = input("Ingrese el isbn del libro:")
                libro =  Libro(titulo, autor, isbn)
                biblioteca.agregar_libro(libro)
                print("Libro agregado exitosamente.")
                
            elif opcion == 2:
                nombre = input("Ingrese el nombre del miembro:")
                dni = input("Ingrese el dni del miembro:")
                miembro = Miembro(nombre, dni)
                biblioteca.agregar_miembro(miembro)
                print("Miembro agregado exitosamente.")
            
            elif opcion == 3:
                print("Libros:")
                biblioteca.mostrar_libros()

            elif opcion == 4:
                print("Miembros:")
                biblioteca.mostrar_miembros()

            elif opcion == 5:
                isbn = input("Ingrese el isbn del libro:")
                dni = input("Ingrese el dni del miembro:")
                biblioteca.prestar_libro(dni, isbn)

            elif opcion == 6:
                isbn = input("Ingrese el isbn del libro que se quiere devolver:")
                dni = input("Ingrese el dni del miembro:")
                biblioteca.devolver_libro(dni, isbn)
                print("Libro devuelto exitosamente.")

            elif opcion == 7:
                biblioteca.consultar_estado_libros()

            elif opcion == 8:
                biblioteca.consultar_estado_miembros()

            elif opcion == 9:
                print("Programa finalizado.")
                break

        except ValueError:
            print("Error: debe ingresar un número")

        except Exception as e:
            print(f"Ocurrió un error: {e}")
            
main()