class Cuenta:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto

    def retirar(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
        else:
            print("Fondos insuficientes")

class CuentaAhorros(Cuenta):
    def aplicar_interes(self, tasa):
        self.saldo *= (1 + tasa)

class CuentaCorriente(Cuenta):
    def __init__(self, saldo=0, sobregiro=100):
        super().__init__(saldo)
        self.sobregiro = sobregiro

    def retirar(self, monto):
        if monto <= self.saldo + self.sobregiro:
            self.saldo -= monto
        else:
            print("Límite de sobregiro excedido")
 
ahorros = CuentaAhorros(1000)
ahorros.aplicar_interes(0.05)
print("Ahorros:", ahorros.saldo)

cc = CuentaCorriente(200, 300)
cc.retirar(400)
print("Cuenta Corriente:", cc.saldo)
