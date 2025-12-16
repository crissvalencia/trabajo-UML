class Editorial:
    def __init__(self, nombre, direccion, telefono):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
    
    def vender(self):
        print(f"Editorial {self.nombre} está vendiendo publicaciones.")
    
    def mostrar_info(self):
        print(f"Editorial: {self.nombre}")
        print(f"Dirección: {self.direccion}")
        print(f"Teléfono: {self.telefono}")