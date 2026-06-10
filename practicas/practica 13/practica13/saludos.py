def saludar():
    print("Hola, te estoy saludando desde la función saludar() " \
          "del módulo saludos")
    
def suma(n1, n2):
    suma = n1 + n2
    print(suma)

def resta(n1, n2):
    resta = n1 - n2
    print(resta)

def multiplicacion(n1, n2):
    multiplicacion = n1 * n2
    print(multiplicacion)

def division(n1, n2):
    division = n1 / n2
    print(division)

class Saludo():
    def __init__(self):
        print("Hola, te estoy saludando desde el __init__"  \
              "de la clase Saludo")    