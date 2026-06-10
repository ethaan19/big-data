print("-- EJERCICIO 1 --")
a = [x for x in range(2, 51) if x % 2 == 0 and x % 4 == 0]
print(a)

print()
print("-- EJERCICIO 2 --")
mat = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
b = [x for ele in mat for x in ele]
print(b)

print()
print("-- EJERCICIO 3 --")
import random
num_random = [random.randint(15, 45) for x in range(10)]
menores_30 = [x for x in num_random if x < 30]
mayores_30 = [x for x in num_random if x >= 30]
print(mayores_30, "- números menores que 30:",len(menores_30))


print()
print("-- EJERCICIO 4 --")
lista = [(1, 2), (), (3, 4), (), (5,), (6, 7, 8), ()]
lista_limpia = [x for x in lista if x]
print(lista_limpia)

print()
print("-- EJERCICIO 5 --")
python = "Es un lenguaje de programación muy popular en ML , NN, IA y GenAI"
frase_formateada = " ".join([palabra.capitalize() for palabra in python.split()])
print(frase_formateada)

print()
print("-- EJERCICIO 6 --")
inventario = {
    "Laptop Dell XPS-15": {"precio": 1200, "stock": 5, "cat": "Electrónica"},
    "Mouse RGB 2024!": {"precio": 45, "stock": 0, "cat": "Periféricos"},
    "Teclado Mecánico Pro": {"precio": 180, "stock": 12, "cat": "Periféricos"},
    "Monitor 4K Ultra": {"precio": 450, "stock": 3, "cat": "Electrónica"},
    "Auriculares BT-500": {"precio": 95, "stock": 8, "cat": "Audio"},
    "Webcam HD Plus+": {"precio": 110, "stock": 0, "cat": "Periféricos"},
    "SSD 1TB NVMe": {"precio": 130, "stock": 20, "cat": "Almacenamiento"}
}
vocales = "aeiouAEIOUáéíóúÁÉÍÓÚ"
nuevo_inventario = {"".join([char for char in clave.lower() if char.isalnum() and char not in vocales]): ("precio:",valor["precio"], "stock:",valor["stock"], "cat:",valor["cat"])
                    for clave, valor in inventario.items()
                    if valor["stock"] > 0 and valor["precio"] > 100
                }
print(nuevo_inventario)

# inventarionuevo = {}
# for clave, valor in inventario.items():
#     if valor["stock"] > 0 and valor["precio"] > 100:
#         clavelimpia=""
#         for char in clave.lower():
#             if char.isalnum() and char not in vocales:
#                 clavelimpia += char
#         inventarionuevo[clavelimpia] = ("precio:",valor["precio"], "stock:",valor["stock"], "cat:",valor["cat"])
# print("FOKJHFDS:",inventarionuevo)

print()
print("-- EJERCICIO 7 --")
mat1 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
mat2 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
mat3 = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]

for i in range(len(mat1)):
    for j in range(len(mat1[0])):
        mat3[i][j] = mat1[i][j] + mat2[i][j]
print(mat3)

mat3 = [
    [mat1[i][j] + mat2[i][j] for j in range(len(mat1[0]))]
    for i in range(len(mat1))
]
print(mat3)

print()
print("-- EJERCICIO 8 --")
emp = {
    'A101': {'name': 'Ashish', 'age': 30, 'salary': 21000},
    'B102': {'name': 'Dinesh', 'age': 25, 'salary': 12200},
    'A103': {'name': 'Ramesh', 'age': 28, 'salary': 11000},
    'D104': {'name': 'Akheel', 'age': 30, 'salary': 18000},
    'A105': {'name': 'Akaash', 'age': 32, 'salary': 20000}
}
emp_a = {k: v for (k, v) in emp.items() if k.startswith("A")}
print("Códigos que empiezan por A:",emp_a)
emp_code_name = {k: v["name"] for (k, v) in emp.items()}
print("Código + nombre:",emp_code_name)
emp_code_edad = {k: v["age"] for (k, v) in emp.items()}
print("Código + edad:",emp_code_edad)
emp_code_edad_mayor_30 = {k: v["age"] for (k, v) in emp.items() if v["age"] >= 30}
print("Código + edad > 30:",emp_code_edad_mayor_30)
emp_code_name_a = {k: v["name"] for (k, v) in emp.items() if v["name"].startswith("A")}
print("Código + nombre que empieza por A:",emp_code_name_a)
emp_code_salario_range = {k: v["salary"] for (k, v) in emp.items() if v["salary"] in range(13000, 20001)}
print("Código + salario entre 13000 y 20000:",emp_code_salario_range)

print()
print("-- EJERCICIO 9 --")
coordenadas = [(i, j) for i in range(1, 6) for j in range(1, 6)]
print("A)",coordenadas)

lista_random = [random.randint(1, 20) for _ in range(20)]
lista_multiplicada = [ele * 10 for ele in lista_random]
print("B)",lista_multiplicada)

fib = [0, 1]
[fib.append(fib[-1] + fib[-2]) for _ in range(18)]
print("C)",fib)

lista_pares = [i for i in range(1, 21) if i % 2 == 0]
lista_impares = [i for i in range(1, 21) if i % 2 != 0]
print("D) Pares:", lista_pares,"/ Impares:",lista_impares)

lista_random2 = [random.randint(-20, 20) for _ in range(10)]
lista_positivos = [num for num in lista_random2 if num > 0]
lista_negativos = [num for num in lista_random2 if num < 0]
print("E) Positivos:",lista_positivos,"/ Negativos:",lista_negativos)

cadenas = ["hola", "python", "ejercicio", "cadena", "mayúsculas"]
cadenas_mayus = [ele.upper() for ele in cadenas]
print("F)",cadenas_mayus)

lista_farenheits = [32, 41, 55, 60, 72, 80, 90, 100, 104, 120]
lista_grados_celsius = [round((ele - 32) * 5/9, 2) for ele in lista_farenheits]
print("G)",lista_grados_celsius)

mat4 = [[40 + 4 * (i * 5 + j) for j in range(5)] for i in range(4)]
print("H)",mat4)

i = [n for n in range(10, 30) if n % 2 == 0]
print("I)",i)

j = {n for n in range(21, 40) if n % 2 == 0}
print("J)",j)

sent = 'Pack my box with five dozen liquor jugs'
k = {palabra for palabra in sent.split() if palabra not in ("my", "box")}
print("K)",k)

diccionario = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5}
nuevo_diccionario = {clave.upper(): valor * 100 for (clave, valor) in diccionario.items()}
print("L)",nuevo_diccionario)

diccionario2 = {'AMOL': 20, 'ANIL': 12, 'SUNIL': 13, 'RAMESH': 10}
nuevo_diccionario2 = {clave.capitalize(): valor ** 2 for (clave, valor) in diccionario2.items()}
print("M)",nuevo_diccionario2)

lst = ['Amol', 'Vijay', 'Vinay', 'Rahul', 'Sandeep']
nueva_lista = {ele.upper() for ele in lst}
print("N)",nueva_lista)


print()
print("-- EJERCICIO 10 --")
maximo = max(diccionario.items(), key = lambda x:x[1])
minimo = min(diccionario.items(), key = lambda x:x[1])
print(maximo, minimo)


print()
print("-- EJERCICIO 11 --")
mascotas = {
    "Pipo" : {"tipo": "perro", "edad" : 8},
    "Odin" : {"tipo": "gato", "edad" : 1},
    "Yumi": {"tipo": "conejo", "edad": 6},
    "Kira": {"tipo": "perro", "edad": 7}
}
from functools import reduce
filtro_perros = filter(lambda item: item[1]["tipo"] == "perro", mascotas.items())
edades_perros = map(lambda item: item[1]["edad"], filtro_perros)
suma_edades = reduce(lambda x, y: x + y, edades_perros)
print("A)",suma_edades)

lst = [1.25, 3.22, 4.68, 10.95, 32.55, 12.54]
import math
areas = list(map(lambda radio: round(math.pi * radio ** 2, 2), lst))
print("B)",areas)

nums = [10, 20, 30, 40, 50, 60, 70, 80]
strs = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
tuplas = list(map(lambda n_s: (n_s[0], n_s[1]), zip(nums, strs)))
print("C)",tuplas)

calificaciones = {
    "Ana": 55,
    "Luis": 39,
    "Marta": 67,
    "Pedro": 27,
    "Sofía": 84,
    "Juan": 41
}
aprobados = list(map(lambda item: item[0], filter(lambda item: item[1] > 40, calificaciones.items())))
print("D)",aprobados)

lst = ['Malayalam', 'Drawing', 'madamlamadam', '1234321']
palindromos = filter(lambda s: s.lower() == s.lower()[::-1], lst)
print("E)")
list(map(print, palindromos))

empleados = ['Sebastian', 'Maria', 'Jonathan', 'Alexandra', 'Luis', 'Carlos', 'Valentina', 'Patricia']
empleados_filtrados = list(filter(lambda nombre: len(nombre) > 8, empleados))
print("F)",empleados_filtrados)

empleados = {
    "e1": {"nombre": "Ana", "apellido": "García", "edad": 28, "grado": "Experto"},
    "e2": {"nombre": "Luis", "apellido": "Martínez", "edad": 35, "grado": "Semiexperto"},
    "e3": {"nombre": "Carla", "apellido": "Silva", "edad": 41, "grado": "Altamente experto"},
    "e4": {"nombre": "Pedro", "apellido": "Soto", "edad": 39, "grado": "Altamente experto"},
    "e5": {"nombre": "Sofía", "apellido": "Blanco", "edad": 29, "grado": "Experto"}
}
altamente = filter(lambda emp: emp["grado"] == "Altamente experto", empleados.values())
lista_resultado = list(map(lambda emp: emp["nombre"] + " " + emp["apellido"] + " (" + emp["grado"] + ")", altamente))
print("G)",lista_resultado)

lst = ['Benevolent', 'Dictator', 'For', 'Life']
resultado = reduce(lambda acc, x: acc + " " + x, lst)
print("H)", resultado)

lst = ['Rahul', 'Priya', 'Chaaya', 'Narendra', 'Prashant']
nombres_mayusculas = list(map(lambda nombre: nombre.upper(), lst))
print("I)",nombres_mayusculas)