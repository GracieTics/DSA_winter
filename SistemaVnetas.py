"""
Problema: Sistema básico de ventas por vendedor
Contexto
Una empresa desea llevar el control de sus vendedores y las ventas realizadas por cada uno durante el día. Cada vendedor tiene múltiples ventas registradas y se necesita obtener información básica a partir de estos datos.
Estructura de datos esperada
Se utilizará un diccionario donde:
Clave: nombre del vendedor (string).
Valor: lista de montos de ventas (lista de números).

Instrucciones
1. Crea una clase llamada SistemaVentas.
2. La clase debe tener:
Un constructor que inicialice un diccionario vacío de vendedores.
Un método agregar_vendedor que reciba el nombre del vendedor y lo agregue al sistema con una lista vacía de ventas.
Un método registrar_venta que reciba el nombre del vendedor y el monto de la venta, y agregue el monto a su lista correspondiente.
Un método mostrar_ventas que muestre cada vendedor con todas sus ventas.
Un método total_vendedor que reciba el nombre de un vendedor y muestre el total de ventas realizadas (calculado manualmente).
Un método mejor_vendedor que determine y muestre el nombre del vendedor con mayor total de ventas.
3. En el programa principal:
Registra varios vendedores.
Agrega múltiples ventas a cada vendedor.
Muestra todas las ventas.
Muestra el vendedor con mayores ventas.
"""

class SistemaVentas: 
    def __init__(self):
        self.vendedores = {}

    def agregar_vendedor(self, nombre):
        if nombre not in self.vendedores:
            self.vendedores[nombre] = []

    def registrar_venta(self, nombre, monto):
        if nombre in self.vendedores:
            self.vendedores[nombre].append(monto)
        else: 
            print(f"El vendedor {nombre} no se encuentra en el sistema")
    
    def mostrar_ventas(self):
        print('VENDEDORES')
        for nombre in self.vendedores:
            print(f'Vendedor: {nombre}, Ventas: {self.vendedores[nombre]}')
        
    def total_vendedor(self, nombre):
        if nombre in self.vendedores:
            ventas = self.vendedores[nombre]
            total = 0
            for monto in ventas:
                total += monto
            print(f'{nombre}: Ventas realizadas: {total} - {ventas}')
            return total
    
    def mejor_vendedor(self):
        mejor_vendedor = None
        mayor_venta = 0
        for nombre in self.vendedores:
            total = 0
            for ventas in self.vendedores[nombre]:
                total += ventas
            if total > mayor_venta:
                mayor_venta = total
                mejor_vendedor = nombre
        print(f'Mejor vendedor: {nombre}, total de ventas:{mayor_venta}')

V1 = SistemaVentas()
V1.agregar_vendedor('Laura')
V1.agregar_vendedor('Pepe')
V1.agregar_vendedor('Chucho')
V1.registrar_venta('Laura', 10)
V1.registrar_venta('Laura', 12)
V1.registrar_venta('Laura', 30)
V1.registrar_venta('Pepe', 10)
V1.registrar_venta('Pepe', 20)
V1.registrar_venta('Pepe', 30)
V1.registrar_venta('Chucho', 50)
V1.registrar_venta('Chucho', 5)
V1.registrar_venta('Chucho', 2)
V1.mostrar_ventas()
V1.mostrar_ventas()
V1.mostrar_ventas()
V1.total_vendedor('Laura')
V1.total_vendedor('Pepe')
V1.total_vendedor('Chucho')
V1.mejor_vendedor()