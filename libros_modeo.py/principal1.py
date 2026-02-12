from libro_modelo import Libro_modelo
from Autores import autor
from Libro_bd import base_datos_libro
from api_datos_autores import Api_lista_autores

# Creación de objetos principales
obj_api_autores= Api_lista_autores()
obj_bd= base_datos_libro()

# Creación de objetos tipo libro
obj_libro1 =Libro_modelo("6 de enero","343 ","Moana","Accion")
obj_libro2 =Libro_modelo("7 de enero","356 ","Yo antes de ti","romance")
obj_libro3 =Libro_modelo("30 de octubre","309 ","El principito","Aventura")

# Guardado individual de libros
obj_bd.guardar_libros(obj_libro1)
obj_bd.guardar_libros(obj_libro2)
obj_bd.guardar_libros(obj_libro3)

# Mostrar libros actuales
obj_bd.mostrar_info()

print("Se extendio la lista")

# Extensión de la lista con nuevos libros
obj_libro4 =Libro_modelo("9 de febrero","404 ","la aventuras de ani","comedia")
obj_libro5 =Libro_modelo("21 de octubre","309 ","la reina de las lagrimas","romance")
lista=[obj_libro4, obj_libro5]
obj_bd.extender_libros(lista)

obj_bd.mostrar_info()

print("Se inserto un elementos")

# Inserción de libro en posición específica
obj_libro6=Libro_modelo("25 de agosto","377 ","rosas azules","romance")
obj_bd.Insertar_libros(3, obj_libro6 )

obj_bd.mostrar_info()

print("Se removio un objecto")

# Eliminación de libro por objeto
obj_bd.Remover_libros(obj_libro1)

obj_bd.mostrar_info()

print("Se elimino un objeto")

# Eliminación de libro por índice
obj_bd.Eliminar_libros(4)

obj_bd.mostrar_info()

print("Libro buscado")

# Búsqueda de libro en la lista
indice_libro=obj_bd.buscar_libros(obj_libro2)
print(f"Libro encontrado en indice: {indice_libro}")

print("contar libros")

# Conteo de libros por categoría
cantidad = obj_bd.contar_libros("romance")
print(f"Hay {cantidad} libros de romance")

print("Libros ordenados")

# Ordenamiento de libros
obj_bd.ordenar_libros()
obj_bd.mostrar_info()

print("Libros invertidos")

# Inversión del orden de libros
obj_bd.invertir_libros()
obj_bd.mostrar_info()


# ---------------- AUTORES ----------------

# Creación de listas con datos de autores
lista_datos_autor=["Emy","Lozano", "23/06/2005", "Colombiana"]
lista_datos_autor1=["Pedrito","Perez", "24/06/1992", "Argentino"]
lista_datos_autor2=["Salome","Gomez", "29/12/2000", "Estadonudense"]

print("Autor")

# Guardado individual de autores
obj_api_autores.guardar_autores(lista_datos_autor)
obj_api_autores.guardar_autores(lista_datos_autor1)
obj_api_autores.guardar_autores(lista_datos_autor2)

obj_api_autores.mostrar_info()

print("Lista extendida")

# Extensión de lista de autores
Lista_nueva=[["Emilino","Paez", "26/09/2000", "Venezolano"],["Emilse","Prado", "23/12/2004", "Colombiana"]]
obj_api_autores.extender_autores(Lista_nueva)
obj_api_autores.mostrar_info()

print("Lista insertada")

# Inserción de autor en posición específica
lista_datos_autor3=["Jorge","Perez", "28/07/2003", "Perueano"]
obj_api_autores.Insertar_autores(lista_datos_autor3,3)
obj_api_autores.mostrar_info()

print("Lista removida")

# Eliminación de autor por valor
obj_api_autores.Remover_autores(lista_datos_autor)
obj_api_autores.mostrar_info()

print("Lista eliminada")

# Eliminación de autor por índice
obj_api_autores.Eliminar_autores(3)
obj_api_autores.mostrar_info()

print("Buscar lista")

# Búsqueda de autor en la lista
info=obj_api_autores.buscar_autores(lista_datos_autor2)
print(info)

print("Listas contadas")

# Conteo de autores por nombre
cantidad = obj_api_autores.contar_autores("Jorge")
print("El nombre aparece", cantidad, "veces")

print("Autores ordenados")

# Ordenamiento de autores
obj_api_autores.ordenar_autores()
obj_api_autores.mostrar_info()

print("invertir_autores")

# Inversión del orden de autores
obj_api_autores.invertir_autores()
obj_api_autores.mostrar_info()
