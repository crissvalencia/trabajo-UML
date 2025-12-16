from libro import Producto

class ArticuloOnline(Producto):
    def __init__(self, precio, titulo, autor, editorial, anio_edicion, preferencias, tema):
        super().__init__(precio, titulo, autor, editorial, anio_edicion, preferencias)
        self.tema = tema
    
    def publicar(self):
        print(f"Publicando artículo online: '{self.titulo}' sobre {self.tema}.")
    
    def mostrar_info(self):
        print(f"Artículo Online: {self.titulo}")
        print(f"Tema: {self.tema}")
        print(f"Autor: {self.autor}")
        print(f"Disponible en línea - Precio: ${self.precio}")