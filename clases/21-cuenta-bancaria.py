class ErrorRetiro(Exception):
    def __init__(self, mensaje, codigo):
        self.mensaje = mensaje
        self.codigo = codigo


class Cuenta_Bancaria:
    def __init__(self, numero_de_cuenta, usuario, saldo):
        self.numero_de_cuenta = numero_de_cuenta
        self.usuario = usuario
        self.saldo = saldo

    def mostrar_saldo(self):
        print(f"Tu saldo disponible es: {self.saldo}")

    def depositar(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Deposito realizado con exito. tu saldo es: {self.saldo}")
        else:
            print("La cantidad a depositar debe ser positiva")

    def retirar(self, cantidad):
        if cantidad <= 0:
            raise ErrorRetiro("La cantidad a retirar debe ser positiva", 400)
        elif cantidad > self.saldo:
            raise ErrorRetiro(
                "Fondos insuficientes para realizar el retiro", 401)
        else:
            self.saldo -= cantidad
            print(f"Tu nuevo saldo es: {self.saldo}")


try:
    cuenta = Cuenta_Bancaria("123456789", "Juan Perez", 1000)
    cuenta.mostrar_saldo()
    cuenta.depositar(500)
    cuenta.retirar(2000)
except ErrorRetiro as e:
    print(e)

try:
    cuenta.retirar(-100)
except ErrorRetiro as e:
    print(e)
