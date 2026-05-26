from libros import Libro
from miembros import Miembro

class Biblioteca:

    def __init__(self):
        self.libros = []
        self.miembros = []

    def agregar_libro(self, libro: Libro): 
        if isinstance(libro, Libro):                               
            self.libros.append(libro)
            
    def agregar_miembro(self, miembro):
        if isinstance(miembro, Miembro): 
            self.miembros.append(miembro)

    def mostrar_libros(self):
        for libro in self.libros:
            print(libro.titulo)

    def mostrar_miembros(self):
        for miembro in self.miembros:
            print(miembro.nombre)
    
    def prestar_libro(self, dni , isbn):

        miembro_encontrado = False

        for m in self.miembros:
            if m.dni == dni:
                miembro_encontrado = True
        
        if not miembro_encontrado:
            print("El miembro no existe.")
            return

        for l in self.libros:
            if l.isbn == isbn:
                if l.estaDisponible(): 
                    l.marcarPrestado()

                    for m in self.miembros:
                        if m.dni == dni:
                            m.tomarPrestado (isbn)
                    print("Libro prestado exitosamente.")
                else:
                    print("El libro no está disponible.")
                return
            
        print("El libro no existe.")
                

    def devolver_libro(self, dni , isbn):
        for l in self.libros:
            if l.isbn == isbn:
                if l.estaDisponible():  
                    print("Este libro ya está disponible.")
                else:
                    l.marcarDevuelto()

        for m in self.miembros:
            if m.dni == dni:
                m.devolverPrestado (isbn)
    
    def consultar_estado_libros(self):
        for l in self.libros:
            if l.estaDisponible():                   
                print(l.titulo, " está disponible.")
            else:
                for m in self.miembros:
                    if l.isbn in m.librosM:
                        print("El libro ", l.titulo, " ya fue prestado a: ", m.nombre)

    def consultar_estado_miembros(self):
        for m in self.miembros:
            print(m.nombre)
            if m.librosM:
                print("Libros prestados: ")
                for isbn in m.librosM:
                    print(isbn)
            else:
                print("No tiene libros prestados.")