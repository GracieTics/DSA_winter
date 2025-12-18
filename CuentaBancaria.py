class CuentaBancaria:
    def __init__(self, nombre, saldo):
        self.nombre = nombre
        self.saldo = saldo 
    def mostrar_info(self):
        print(f'Hola {self.nombre}, tu saldo actual es: ${self.saldo}')
    def depositar(self, deposito):
        self.saldo += deposito
    def retirar(self, retiro):
        if retiro <= self.saldo:
            self.saldo -= retiro
        else:
            print('ERROR ingresa una cantidad igual o menos que tu saldo')

C1 = CuentaBancaria('Laura Perez', 1500)
C1.mostrar_info()
C1.depositar(300)
C1.mostrar_info()
C1.retirar(1700)
C1.mostrar_info()

C2 = CuentaBancaria('Luis Ortiz', 700)
C2.mostrar_info()
C2.depositar(250)
C2.mostrar_info()
C2.retirar(1200)
C2.mostrar_info()