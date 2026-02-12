class Api_lista_autores:

    # Constructor que inicializa la lista de autores
    def __init__(self):
        self.Api_lista_autores= []
    
    # Agrega un autor a la lista
    def guardar_autores(self, lista_autor):
        self.Api_lista_autores.append(lista_autor)
        
    # Agrega varios autores a la vez
    def extender_autores(self, Nueva_lista ):
        self.Api_lista_autores.extend(Nueva_lista)
    
    # Inserta un autor en una posición específica
    def Insertar_autores(self, lista_autor, pos_index):
        self.Api_lista_autores.insert(pos_index, lista_autor)

    # Elimina un autor por su valor
    def Remover_autores(self, lista_autor):
        self.Api_lista_autores.remove(lista_autor)

    # Elimina un autor según su índice
    def Eliminar_autores(self, pos_index):
        self.Api_lista_autores.pop(pos_index)

    # Busca un autor dentro de la lista
    def buscar_autores(self, Nombre_lista):
        if Nombre_lista in self.Api_lista_autores:
            info=f"Autor encontrado en el índice:", self.Api_lista_autores.index(Nombre_lista)
        else:
            info=f"Autor no encontrado"
        return info

    # Cuenta cuántas veces se repite un nombre
    def contar_autores(self, nombre):
        contador = 0
        for autor in self.Api_lista_autores:
            if autor[0].strip().lower() == nombre.strip().lower():
                contador += 1
        return contador

    # Ordena la lista de autores
    def ordenar_autores(self):
        self.Api_lista_autores.sort()
    
    # Invierte el orden de la lista
    def invertir_autores(self):
        self.Api_lista_autores.reverse()  

    # Muestra todos los autores guardados
    def mostrar_info(self):
        for i in range(len(self.Api_lista_autores)):
            print(self.Api_lista_autores[i])
