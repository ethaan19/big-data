def guiones(cadena):
    cadena = cadena.replace(" ", "-")
    return cadena

def lista_random():
    import random
    lista = [random.randint(1, 10) for _ in range(10)]
    print(lista)