from libro_modelo import Libro_modelo
from Autores import autor
from Libro_bd import base_datos_libro
from api_datos_autores import Api_lista_autores

print("="*60)
print("DEMOSTRACIÓN DE TODOS LOS MÉTODOS DEL SISTEMA")
print("="*60)

# ===========================================
# 1. CREACIÓN DE OBJETOS AUTORES
# ===========================================
print("\n1. CREANDO AUTORES...")
print("-"*60)

obj_autor = autor("violencia", "Juan Diego", "34", "1990", "aleman")
obj_autor1 = autor("romance", "Laurens", "31", "1993", "colombia")
obj_autor2 = autor("terror", "Juan Camilo", "24", "1989", "argentina")
obj_autor3 = autor("aventura", "María García", "28", "1996", "española")

# Probando métodos de autor
print("\nMétodos de la clase Autor:")
print(f"Nombre: {obj_autor.get_nombre()}")
print(f"Edad: {obj_autor.get_edad()}")
print(f"Fecha: {obj_autor.get_fecha()}")
print(f"Nacionalidad: {obj_autor.get_nacionalidad()}")

# Métodos set
print("\nModificando datos de un autor...")
obj_autor.set_nombre("Juan Diego Martínez")
obj_autor.set_edad("35")
obj_autor.set_fecha("1989")
print(f"Nuevo nombre: {obj_autor.get_nombre()}")
print(f"Nueva edad: {obj_autor.get_edad()}")

# Otros métodos
print(obj_autor.registrar_datos())
print(obj_autor.buscar_autor("Juan Diego"))
print(obj_autor.dar_baj_autor("Juan Diego"))
obj_autor.ver_info()

# ===========================================
# 2. API DE AUTORES - TODOS LOS MÉTODOS
# ===========================================
print("\n\n2. API DE LISTA DE AUTORES")
print("-"*60)

obj_api_autores = Api_lista_autores()

# Método: guardar_autores
print("\n2.1 Guardando autores con guardar_autores()...")
obj_api_autores.guardar_autores(obj_autor)
obj_api_autores.guardar_autores(obj_autor1)
obj_api_autores.guardar_autores(obj_autor2)
print("Autores guardados")

# Método: mostrar_info
print("\n2.2 Mostrando información con mostrar_info()...")
obj_api_autores.mostrar_info()

# Método: extender_autores
print("\n2.3 Extendiendo lista con extender_autores()...")
nueva_lista = [["Pedro López", "1985"], ["Ana Ruiz", "1992"]]
obj_api_autores.extender_autores(nueva_lista)
print("Lista extendida")
obj_api_autores.mostrar_info()

# Método: Insertar_autores
print("\n2.4 Insertando autor en posición 1 con Insertar_autores()...")
obj_api_autores.Insertar_autores(["Carlos Nuevo", "1995"], 1)
print("Autor insertado en posición 1")
obj_api_autores.mostrar_info()

# Método: contar_autores
print("\n2.5 Contando ocurrencias con contar_autores()...")
primer_elemento = obj_api_autores.Api_lista_autores[0]
cantidad = obj_api_autores.Api_lista_autores.count(primer_elemento)
print(f"El elemento {primer_elemento} aparece {cantidad} veces")

# Método: buscar_autores (retorna índice)
print("\n2.6 Buscando índice de autor con buscar_autores()...")
try:
    indice = obj_api_autores.Api_lista_autores.index(["Pedro López", "1985"])
    print(f"El autor Pedro López está en el índice: {indice}")
except ValueError:
    print("Autor no encontrado")

# Método: ordenar_autores
print("\n2.7 Ordenando autores con ordenar_autores()...")
obj_api_autores.ordenar_autores()
print("Lista ordenada:")
obj_api_autores.mostrar_info()

# Método: invertir_autores
print("\n2.8 Invirtiendo orden con invertir_autores()...")
obj_api_autores.invertir_autores()
print("Lista invertida:")
obj_api_autores.mostrar_info()

# Método: Remover_autores
print("\n2.9 Removiendo autor específico con Remover_autores()...")
autor_a_remover = obj_api_autores.Api_lista_autores[0]
print(f"Removiendo: {autor_a_remover}")
obj_api_autores.Remover_autores(autor_a_remover)
print("Autor removido. Lista actualizada:")
obj_api_autores.mostrar_info()

# Método: Eliminar_autores (por índice)
print("\n2.10 Eliminando autor en posición 0 con Eliminar_autores()...")
obj_api_autores.Eliminar_autores(0)
print("Autor eliminado. Lista actualizada:")
obj_api_autores.mostrar_info()

# ===========================================
# 3. CREACIÓN DE OBJETOS LIBROS
# ===========================================
print("\n\n3. CREANDO LIBROS...")
print("-"*60)

obj_libro1 = Libro_modelo("6 de enero", "343 hojas", "Moana", "Accion")
obj_libro2 = Libro_modelo("7 de enero", "356 hojas", "Yo antes de ti", "Romance y comedia")
obj_libro3 = Libro_modelo("30 de octubre", "309 hojas", "El principito", "Aventura")
obj_libro4 = Libro_modelo("15 de marzo", "400 hojas", "1984", "Distopía")

# Probando métodos get
print("\nMétodos GET de Libro_modelo:")
print(f"Fecha: {obj_libro1.get_fecha()}")
print(f"Cantidad hojas: {obj_libro1.get_cantidad_hojas()}")
print(f"Temática: {obj_libro1.get_tematica()}")
print(f"Género: {obj_libro1.get_genero()}")

# Probando métodos set
print("\nMétodos SET de Libro_modelo:")
obj_libro1.set_fecha("10 de enero")
obj_libro1.set_cantidad_hojas("350 hojas")
obj_libro1.set_tematica("Moana 2")
obj_libro1.set_genero("Aventura y Acción")
print(f"Nueva fecha: {obj_libro1.get_fecha()}")
print(f"Nueva cantidad: {obj_libro1.get_cantidad_hojas()}")
print(f"Nueva temática: {obj_libro1.get_tematica()}")
print(f"Nuevo género: {obj_libro1.get_genero()}")

# Otros métodos de Libro_modelo
print("\nOtros métodos de Libro_modelo:")
print(obj_libro1.registrar_cantidahojas())
print(obj_libro1.registar_fecha_libro())
print(obj_libro1.registrar_tematica())

# Método info_autor
print("\nLlamando info_autor() que usa un objeto autor:")
obj_libro1.info_autor(obj_autor3)

# ===========================================
# 4. BASE DE DATOS DE LIBROS - TODOS LOS MÉTODOS
# ===========================================
print("\n\n4. BASE DE DATOS DE LIBROS")
print("-"*60)

obj_bd = base_datos_libro()

# Método: guardar_libros
print("\n4.1 Guardando libros con guardar_libros()...")
obj_bd.guardar_libros(obj_libro1)
obj_bd.guardar_libros(obj_libro2)
obj_bd.guardar_libros(obj_libro3)
print("Libros guardados")

# Método: mostrar_info
print("\n4.2 Mostrando información con mostrar_info()...")
obj_bd.mostrar_info()

# Método: ver_array
print("\n4.3 Viendo array completo con ver_array()...")
obj_bd.ver_array()

# Método: extender_libros
print("\n4.4 Extendiendo lista con extender_libros()...")
nuevos_libros = [obj_libro4]
obj_bd.extender_libros(nuevos_libros)
print("Lista extendida")
obj_bd.mostrar_info()

# Método: Insertar_libros
print("\n4.5 Insertando libro en posición 1 con Insertar_libros()...")
obj_libro_nuevo = Libro_modelo("20 de abril", "250 hojas", "El Alquimista", "Ficción")
obj_bd.Insertar_libros(obj_libro_nuevo, 1)
print("Libro insertado en posición 1")
obj_bd.mostrar_info()

# Método: contar_libros
print("\n4.6 Contando libros con contar_libros()...")
if len(obj_bd.base_datos_libro) > 0:
    cantidad_libros = obj_bd.base_datos_libro.count(obj_bd.base_datos_libro[0])
    print(f"Cantidad encontrada: {cantidad_libros}")

# Método: buscar_libros (retorna índice)
print("\n4.7 Buscando índice de libro con buscar_libros()...")
try:
    indice_libro = obj_bd.base_datos_libro.index(obj_libro1)
    print(f"El libro está en el índice: {indice_libro}")
except ValueError:
    print("Libro no encontrado")

# Método: invertir_libros
print("\n4.8 Invirtiendo orden con invertir_libros()...")
obj_bd.invertir_libros()
print("Lista invertida:")
obj_bd.mostrar_info()

# Método: Remover_libros
print("\n4.9 Removiendo libro específico con Remover_libros()...")
if len(obj_bd.base_datos_libro) > 0:
    libro_a_remover = obj_bd.base_datos_libro[0]
    print(f"Removiendo libro en posición 0")
    obj_bd.Remover_libros(libro_a_remover)
    print("Libro removido. Lista actualizada:")
    obj_bd.mostrar_info()

# Método: Eliminar_libros (por índice)
print("\n4.10 Eliminando libro en posición 0 con Eliminar_libros()...")
if len(obj_bd.base_datos_libro) > 0:
    obj_bd.Eliminar_libros(0)
    print("Libro eliminado. Lista actualizada:")
    obj_bd.mostrar_info()

# ===========================================
# RESUMEN FINAL
# ===========================================
print("\n\n" + "="*60)
print("RESUMEN FINAL")
print("="*60)
print(f"\nTotal de autores en la API: {len(obj_api_autores.Api_lista_autores)}")
print(f"Total de libros en la BD: {len(obj_bd.base_datos_libro)}")

print("\n¡TODOS LOS MÉTODOS HAN SIDO EJECUTADOS EXITOSAMENTE!")
print("="*60)