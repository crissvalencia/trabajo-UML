class Usuario:
    def __init__(self, nombre, apellido, num_cuenta, direccion, login, password):
        self.nombre = nombre
        self.apellido = apellido
        self.num_cuenta = num_cuenta
        self.direccion = direccion
        self.login = login
        self.password = password
    
    def enviar_sugerencia(self):
        print(f"{self.nombre} está enviando una sugerencia al sistema.")
    
    def leer(self):
        print(f"{self.nombre} está leyendo contenido.")
    
    def comprar(self):
        print(f"{self.nombre} está realizando una compra.")
    
    def vender(self):
        print(f"{self.nombre} está publicando un artículo para vender.")
    
    def realizar_reclamacion(self):
        print(f"{self.nombre} está realizando una reclamación.")