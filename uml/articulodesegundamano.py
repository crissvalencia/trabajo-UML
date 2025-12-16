from libro import Producto

class ArticuloSegundaMano(Producto):
    def __init__(self, precio, titulo, autor, editorial, anio_edicion, preferencias, 
                 clasificacion, tema, vendedor):
        super().__init__(precio, titulo, autor, editorial, anio_edicion, preferencias)
        self.clasificacion = clasificacion
        self.tema = tema
        self.vendedor = vendedor
    
    def mostrar_info(self):
        print(f"Artículo de Segunda Mano: {self.titulo}")
        print(f"Tema: {self.tema}")
        print(f"Clasificación: {self.clasificacion}")
        print(f"Vendedor: {self.vendedor}")
        print(f"Precio: ${self.precio}")