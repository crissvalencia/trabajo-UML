from usuario import Usuario
from libro import Libro
from revista import Revista
from articulodesegundamano import ArticuloSegundaMano
from novedades import Novedades
from articuloonline import ArticuloOnline
from editorial import Editorial
from servidor import Servidor
from procesador import Procesador
from indexeador import Indexador
from recolector import Recolector
from hilo import Hilo

def main():
    print("=" * 60)
    print("SISTEMA DE TIENDA ONLINE - LIBROS Y PUBLICACIONES")
    print("=" * 60)
    
    # Crear servidor y componentes del sistema
    servidor = Servidor()
    procesador = Procesador()
    indexador = Indexador()
    recolector = Recolector()
    hilo = Hilo()
    
    print("\n--- COMPONENTES DEL SISTEMA ---")
    servidor.muestra_pagina()
    procesador.actualiza_catalogo()
    indexador.actualiza_almacen()
    
    print("\n" + "-" * 60 + "\n")
    
    # Crear usuario
    usuario1 = Usuario("Carlos", "Rodríguez", "12345", "Calle 10 #5-20", "carlos123", "pass123")
    print(f"--- USUARIO: {usuario1.nombre} {usuario1.apellido} ---")
    usuario1.leer()
    usuario1.comprar()
    
    print("\n" + "-" * 60 + "\n")
    
    
    editorial1 = Editorial("Planeta", "Bogotá, Colombia", "+57 1 234-5678")
    print("--- EDITORIAL ---")
    editorial1.mostrar_info()
    editorial1.vender()
    
    print("\n" + "-" * 60 + "\n")
    
    # Crear libro
    libro1 = Libro(45000, "Cien Años de Soledad", "Gabriel García Márquez", 
    "Sudamericana", 1967, "Clásicos", "Realismo Mágico")
    print("--- PRODUCTO: LIBRO ---")
    libro1.mostrar_info()
    libro1.ver_catalogo()
    
    print("\n" + "-" * 60 + "\n")
    
    # Crear revista
    revista1 = Revista(15000, "National Geographic", "Varios", "NG Partners", 
     2025, "Ciencia", "Naturaleza")
    print("--- PRODUCTO: REVISTA ---")
    revista1.mostrar_info()
    revista1.comprar()
    
    print("\n" + "-" * 60 + "\n")
    
    # Crear artículo de segunda mano
    articulo_usado = ArticuloSegundaMano(20000, "El Principito", "Antoine de Saint-Exupéry",
    "Salamandra", 2015, "Literatura infantil",
    "Usado - Buen estado", "Filosofía", "Juan Pérez")
    print("--- PRODUCTO: SEGUNDA MANO ---")
    articulo_usado.mostrar_info()
    
    print("\n" + "-" * 60 + "\n")
    
    # Crear novedad
    novedad1 = Novedades(55000, "El Código Da Vinci", "Dan Brown", "Planeta",
    2024, "Bestsellers", "Nuevo lanzamiento", "Misterio")
    print("--- PRODUCTO: NOVEDAD ---")
    novedad1.mostrar_info()
    hilo.busca_novedades()
    recolector.envia_novedades()
    
    print("\n" + "-" * 60 + "\n")
    
    # Crear artículo online
    articulo_web = ArticuloOnline(0, "Introducción a Python", "Varios autores",
     "Web", 2025, "Educación", "Programación")
    print("--- PRODUCTO: ARTÍCULO ONLINE ---")
    articulo_web.mostrar_info()
    articulo_web.publicar()
    
    print("\n" + "-" * 60 + "\n")
    
    # Procesar transacciones
    print("--- PROCESAMIENTO DE TRANSACCIONES ---")
    procesador.realizar_cobro()
    procesador.realizar_pago()
    procesador.modificar_stock()
    indexador.envia_resultado_busqueda()
    servidor.envia_sugerencia()
    
    print("\n" + "=" * 60)
    print("FIN DE LA SIMULACIÓN")
    print("=" * 60)

if __name__ == "__main__":
    main()