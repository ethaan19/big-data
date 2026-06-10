def capitalizar(texto):
    frase_formateada = " ".join([palabra.capitalize() for palabra in texto.split()])
    print(frase_formateada)

def posyneg():
    import random
    lista_random2 = [random.randint(-20, 20) for _ in range(10)]
    lista_positivos = [num for num in lista_random2 if num > 0]
    lista_negativos = [num for num in lista_random2 if num < 0]
    print("Positivos:",lista_positivos,"/ Negativos:",lista_negativos)