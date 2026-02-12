class base_datos_libro:
    def __init__ (self):
        self.base_datos_libro=[]
    
    def guardar_libros(self, obj_libro):
        self.base_datos_libro.append(obj_libro)   
    
    def extender_libros(self, Nueva_lista ):
        self.base_datos_libro.extend(Nueva_lista)
    
    def Insertar_libros(self, pos_index, obj_libro):
        self.base_datos_libro.insert(pos_index, obj_libro)

    def Remover_libros(self, obj_libro):
        self.base_datos_libro.remove(obj_libro)

    def Eliminar_libros(self, pos_index):
        self.base_datos_libro.pop(pos_index)

    def buscar_libros(self, Nombre_obj):
        return self.base_datos_libro.index(Nombre_obj)

    def contar_libros(self, valor):
        contador = 0
        for libro in self.base_datos_libro:
            if libro.get_genero() == valor:
                contador += 1
        return contador

    def ordenar_libros(self):
        self.base_datos_libro.sort(key=self._clave_hoja)
    
    def _clave_hoja(self, libro):
        texto_hojas = libro.get_cantidad_hojas()     
        numero = texto_hojas.split()[0]      
        return int(numero)


    def invertir_libros(self):
        self.base_datos_libro.reverse()

    def mostrar_info(self):
        for i in range(len(self.base_datos_libro)):
            tematica=self.base_datos_libro[i].get_tematica()
            fecha=self.base_datos_libro[i].get_fecha()
            print(f"Tematica libro: {tematica} - Fecha libro: {fecha} , ")