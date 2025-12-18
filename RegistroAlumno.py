"""
Problema: Registro básico de alumnos y sus calificaciones
Contexto
Un docente necesita un sistema sencillo para registrar alumnos y almacenar varias calificaciones por alumno. Cada alumno se identifica por su nombre y tiene asociada una lista de calificaciones.

Instrucciones
1. Crea una clase llamada RegistroAlumnos.
2. La clase debe tener:
Un constructor que inicialice un diccionario vacío.
El diccionario debe usar:
Clave: nombre del alumno (string).
Valor: lista de calificaciones (lista de números).
Un método agregar_alumno que reciba el nombre del alumno y lo agregue al diccionario con una lista vacía de calificaciones.
Un método agregar_calificacion que reciba el nombre del alumno y una calificación, y la agregue a su lista correspondiente.
Un método mostrar_registro que muestre cada alumno con todas sus calificaciones.
Un método promedio_alumno que reciba el nombre de un alumno y muestre su promedio de calificaciones (calculado manualmente).
3. En el programa principal:
Agrega varios alumnos.
Registra varias calificaciones para cada alumno.
Muestra el registro completo.
Consulta el promedio de al menos un alumno.
"""

class RegistroAlumnos:
    def __init__(self):
        self.registro = {}

    def agregar_alumno(self, nombre):
        self.registro[nombre] = []
    
    def agregar_calificacion(self, nombre, calif):
        if nombre in self.registro:
            self.registro[nombre].append(calif)
        else:
            print('El alumno no existe')
    
    def mostrar_registro(self):
        print('Registro de Alumnos')
        for nombre in self.registro:
            print(f'Alumno: {nombre}, Calificaciones: {self.registro[nombre]}')
    
    def promedio_alumno(self, nombre):
        if nombre in self.registro:
            calificaciones = self.registro[nombre]
            promedio = sum(calificaciones)/(len(calificaciones))
            print(f'{nombre}, promedio: {promedio} - {calificaciones}')
        else:
            print(f'El alumno {nombre} no existe')

A1 = RegistroAlumnos()
A1.agregar_alumno('Pepe')
A1.agregar_alumno('Luis')
A1.agregar_calificacion('Pepe', 10)
A1.agregar_calificacion('Pepe', 9)
A1.agregar_calificacion('Pepe', 8)
A1.agregar_calificacion('Luis', 5)
A1.agregar_calificacion('Luis', 7)
A1.agregar_calificacion('Luis', 45)
A1.mostrar_registro()
A1.promedio_alumno('Pepe')
A1.promedio_alumno('Luis')
A1.promedio_alumno('Ana')
