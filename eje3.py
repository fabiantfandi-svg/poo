class CuentaBanco:
    def __init__(self, saldo_inicial=0):
        self.saldo = saldo_inicial

    def depositar(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            return True
        return False

    def retirar(self, cantidad):
        if 0 < cantidad <= self.saldo:
            self.saldo -= cantidad
            return True
        return False

    def consultar_saldo(self):
        return self.saldo

cuenta = CuentaBanco(0)
cuenta.depositar(200000)
cuenta.retirar(100000)
print(f"Saldo actual: {cuenta.consultar_saldo()}")