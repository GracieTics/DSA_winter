"""
Problema: Análisis básico de temperaturas registradas
Contexto
Una estación meteorológica registra temperaturas a lo largo del día. El sistema debe almacenar dichas temperaturas y permitir obtener información básica a partir de la lista de valores registrados.

Instrucciones
1. Crea una clase llamada RegistroTemperaturas.
2. La clase debe tener:
Un constructor que inicialice una lista vacía de temperaturas.
Un método agregar_temperatura que reciba una temperatura (número) y la agregue a la lista.
Un método mostrar_temperaturas que muestre todas las temperaturas registradas.
Un método contar_mayores_a que reciba un valor y regrese cuántas temperaturas son mayores a ese valor.
3. En el programa principal:
Agrega varias temperaturas.
Muestra la lista completa.
Muestra cuántas temperaturas son mayores a un valor dado.

Restricciones
Usa únicamente Python básico.
No utilices librerías externas.
No está permitido usar funciones como max(), min() o sum() (deben recorrer la lista manualmente).
"""

class RegistroTemperatura:
    def __init__(self):
        self.temperatura = []
    
    def agregar_temperatura(self, temperatura):
        self.temperatura.append(temperatura)

    def mostrar_temperatura(self):
        elementos = len(self.temperatura)
        for elemento in range(elementos):
            print(f'{elemento + 1}, {self.temperatura[elemento]}')

    def contar_mayores_a(self, valor):
        contador = 0
        for temp in self.temperatura:
            if temp > valor:
                contador += 1
        return contador
        
T1 = RegistroTemperatura()
T1.agregar_temperatura(25)
T1.agregar_temperatura(15)
T1.agregar_temperatura(10)
T1.agregar_temperatura(36)
T1.mostrar_temperatura()
lim = 25
can = T1.contar_mayores_a(lim)
print(f'Hay {can} temperaturas mayores a {lim} ºC')