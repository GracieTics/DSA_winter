class Grupo:
    def __init__(self, nombre_grupo):
        self.nombre_grupo = nombre_grupo
        self.calificaciones = []
    def agregar_calificacion(self, calificacion):
        self.calificaciones.append(calificacion)
    def mostrar_calificaciones(self):
        print(f'Grupo: {self.nombre_grupo}')
        print('Indice: ')
        elementos = len(self.calificaciones)
        for elemento in range(elementos):
            print(f'{elemento + 1}. {self.calificaciones[elemento]}')
    def obtener_calificacion(self, indice):
        print(f'Indice: {indice}, Calificacion: {self.calificaciones[indice - 1]}')


G1 = Grupo('A')
G1.agregar_calificacion(78)
G1.agregar_calificacion(100)
G1.agregar_calificacion(89)
G1.agregar_calificacion(95)
G1.mostrar_calificaciones()
indice = int(input('Dame el valor del indice: '))
G1.obtener_calificacion(indice)
