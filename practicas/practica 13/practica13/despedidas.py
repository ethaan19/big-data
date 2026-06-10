def despedir():
    print("Hola, me estoy despidiendo desde la función despedir() " \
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

class Despedida():
    def __init__(self):
        print("Hola, me estoy despidiendo desde el __init__"  \
              "de la clase Despedida")    