class Libro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = True

    def estaDisponible(self):  
        return self.disponible
        
    def marcarPrestado(self):
        if self.estaDisponible():
            self.disponible = False
    
    def marcarDevuelto(self):
        self.disponible = True