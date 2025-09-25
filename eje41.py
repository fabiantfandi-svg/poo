class Cuenta:
    def __init__(self, numero, saldo=0):
        self.numero = numero
        self.saldo = saldo

class Transaccion:
    def __init__(self, cuenta, monto, tipo):
        self.cuenta = cuenta
        self.monto = monto
        self.tipo = tipo
        if tipo == "deposito":
            cuenta.saldo += monto
        elif tipo == "retiro" and cuenta.saldo >= monto:
            cuenta.saldo -= monto

class Tarjeta:
    def __init__(self, numero, cuenta):
        self.numero = numero
        self.cuenta = cuenta

class Prestamo:
    def __init__(self, cuenta, monto, interes):
        self.cuenta = cuenta
        self.deuda = monto * (1 + interes)


c = Cuenta("001", 500)
Transaccion(c, 200, "deposito")
print("Saldo:", c.saldo)
