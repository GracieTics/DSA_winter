class ListaReproduccion:
    def __init__(self, nombre_lista):
        self.nombre_lista = nombre_lista
        self.canciones = []
    def agregar_cancion(self, cancion):
        self.canciones.append(cancion)
    def mostrar_canciones(self):
        print(f'Lista de reproduccion: {self.nombre_lista}')
        if self.canciones:
            for i, cancion in enumerate(self.canciones, start = 1):
                print(f'{i}. {cancion}')
        else:
            print('Error la lista aun no tiene canciones')


lista1 = ListaReproduccion('Bachata')
lista1.agregar_cancion('Infieles')
lista1.agregar_cancion('Obsesion')
lista1.agregar_cancion('Propuesta indecente')
lista1.mostrar_canciones()

lista2 = ListaReproduccion('Banda')
lista2.agregar_cancion('El bueno y el malo')
lista2.agregar_cancion('Antecedentes de culpa')
lista2.mostrar_canciones()

lista3 = ListaReproduccion('Cumbia')
lista3.agregar_cancion('Chevere que chevere')
lista3.mostrar_canciones()

lista4 = ListaReproduccion('Regueeton')
lista4.mostrar_canciones()