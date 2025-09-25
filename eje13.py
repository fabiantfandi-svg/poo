class Temperatura:
    def __init__(self, celsius=0):
        self.celsius = celsius

    def a_fahrenheit(self):
        return (self.celsius * 9/5) + 32

    def a_kelvin(self):
        return self.celsius + 273.15

    @staticmethod
    def de_fahrenheit(f):
        return Temperatura((f - 32) * 5/9)

    @staticmethod
    def de_kelvin(k):
        return Temperatura(k - 273.15)

temp = Temperatura(25)
print("F:", temp.a_fahrenheit())  
print("K:", temp.a_kelvin())      

temp2 = Temperatura.de_fahrenheit(77)
print("C:", temp2.celsius)        
