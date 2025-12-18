"""
Problema: Registro básico de productos en una tienda
Contexto
Una tienda pequeña necesita un sistema sencillo para registrar sus productos y consultar información básica de cada uno. Cada producto se identifica por un código único y tiene un precio asociado.

Instrucciones
1. Crea una clase llamada Inventario.
2. La clase debe tener:
Un constructor que inicialice un diccionario vacío de productos.
El diccionario debe usar:
Clave: código del producto (string).
Valor: precio del producto (número).
Un método agregar_producto que reciba el código y el precio de un producto y lo agregue al diccionario.
Un método mostrar_productos que muestre todos los productos con su código y precio.
Un método consultar_precio que reciba un código y muestre el precio del producto correspondiente.
3. En el programa principal:
Agrega varios productos.
Muestra el inventario completo.
Consulta el precio de distintos productos
"""

class Inventario:
    def __init__(self):
        self.productos = {}
    
    def agregar_producto(self, clave, valor):
        if clave not in self.productos: 
            self.productos[clave] = valor

    def mostrar_productos(self):
        print('Registro de Productos')
        for clave, valor in self.productos.items():
            print(f'El producto con el codigo: {clave} tiene un precio: ${valor}')

    def consultar_precio(self, clave):
        if clave in self.productos:
            precio = self.productos[clave]
            print(f'El precio del codigo: {clave} es :${precio}')
            return precio
        else:
            print(f'ERROR el codigo: {clave} no se encuentra en el inventario')
            return None
        
P1 = Inventario()
P1.agregar_producto(56992, 89.99)
P1.agregar_producto(22356, 105.00)
P1.agregar_producto(66978, 150.50)
P1.agregar_producto(12233, 220.69)
P1.agregar_producto(22331, 99.99)
P1.mostrar_productos()
P1.consultar_precio(12233)