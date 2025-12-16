from libro import Producto

class Novedades(Producto):
    def __init__(self, precio, titulo, autor, editorial, anio_edicion, preferencias,
                 clasificacion, tema):
        super().__init__(precio, titulo, autor, editorial, anio_edicion, preferencias)
        self.clasificacion = clasificacion
        self.tema = tema
    
    def cambiar_clasificacion(self):
        nueva_clasificacion = input("Ingrese nueva clasificación: ")
        self.clasificacion = nueva_clasificacion
        print(f"Clasificación actualizada a: {self.clasificacion}")
    
    def mostrar_info(self):
        print(f"Novedad: {self.titulo}")
        print(f"Tema: {self.tema}")
        print(f"Clasificación: {self.clasificacion}")
        print(f"Autor: {self.autor}")
        print(f"Precio: ${self.precio}")