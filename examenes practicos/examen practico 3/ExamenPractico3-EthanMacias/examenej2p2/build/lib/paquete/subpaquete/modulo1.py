def contar_caracteres(texto):
    contador = 0
    for c in texto:
        contador += 1
    print(contador)

def promedio(*args):
    promedio = sum(args) / len(args)
    print(promedio)
