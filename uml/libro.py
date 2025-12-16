class Producto:
    def __init__(self, precio, titulo, autor, editorial, anio_edicion, preferencias):
        self.precio = precio
        self.titulo = titulo
        self.autor = autor
        self.editorial = editorial
        self.anio_edicion = anio_edicion
        self.preferencias = preferencias
    
    def vender(self):
        print(f"Producto '{self.titulo}' está en venta por ${self.precio}.")
    
    def comprar(self):
        print(f"Comprando '{self.titulo}' de {self.autor}.")
    
    def ver_catalogo(self):
        print(f"Viendo catálogo: {self.titulo} - {self.autor} ({self.anio_edicion})")


class Libro(Producto):
    def __init__(self, precio, titulo, autor, editorial, anio_edicion, preferencias, genero):
        super().__init__(precio, titulo, autor, editorial, anio_edicion, preferencias)
        self.genero = genero
    
    def mostrar_info(self):
        print(f"Libro: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Género: {self.genero}")
        print(f"Editorial: {self.editorial}")
        print(f"Año: {self.anio_edicion}")
        print(f"Precio: ${self.precio}")