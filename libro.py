class Libro:
    def __init__(self, titulo, autor, anio_publicacion):
        self.titulo = titulo
        self.autor = autor
        self.anio_publicacion = anio_publicacion

    def mostrar_informacion(self):
        return f"Título: {self.titulo}, Autor: {self.autor}, Año: {self.anio_publicacion}"

    def es_clasico(self):
        anio_actual = 2026
        if anio_actual - self.anio_publicacion > 50:
            return f"{self.titulo} es un libro clásico."
        else:
            return f"{self.titulo} es un libro moderno."


libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
libro2 = Libro("El código Da Vinci", "Dan Brown", 2003)

print("=== Información de libros ===")
print(libro1.mostrar_informacion())
print(libro1.es_clasico())
print()
print(libro2.mostrar_informacion())
print(libro2.es_clasico())
