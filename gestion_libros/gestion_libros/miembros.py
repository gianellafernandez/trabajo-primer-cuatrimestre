class Miembro:
    def __init__(self, nombre, dni):
        self.nombre = nombre
        self.dni = dni
        self.librosM = []
        
    def tomarPrestado (self, isbn):  
        self.librosM.append(isbn)

    def devolverPrestado (self, isbn):  
        self.librosM.remove(isbn)
        