from libro import Producto

class Revista(Producto):
    def __init__(self, precio, titulo, autor, editorial, anio_edicion, preferencias, categoria):
        super().__init__(precio, titulo, autor, editorial, anio_edicion, preferencias)
        self.categoria = categoria
    
    def mostrar_info(self):
        print(f"Revista: {self.titulo}")
        print(f"Categoría: {self.categoria}")
        print(f"Editorial: {self.editorial}")
        print(f"Año: {self.anio_edicion}")
        print(f"Precio: ${self.precio}")