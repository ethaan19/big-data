from paquete1.subpaquete1.modulo1 import saludar
from paquete1.subpaquete1.modulo2 import despedir
from paquete1.subpaquete2.modulo1 import sumar
from paquete1.subpaquete2.modulo2 import restar
from paquete2.subpaquete1.modulo1 import multiplicar
from paquete2.subpaquete1.modulo2 import dividir
from paquete2.subpaquete2.modulo1 import potencia
from paquete2.subpaquete2.modulo2 import raiz
saludar()
despedir()
sumar(2, 2)
restar(14, 7)
multiplicar(5, 4)
dividir(56, 8)
potencia(9, 3)
raiz(36)

import paquete1.subpaquete1
import paquete1.subpaquete2
import paquete2.subpaquete1
import paquete2.subpaquete2
print(paquete1.subpaquete1.Saludo())
print(paquete1.subpaquete1.Despedida())
print(paquete1.subpaquete2.Suma(2, 2))
print(paquete1.subpaquete2.Resta(14, 7))
print(paquete2.subpaquete1.Multiplicar(5, 4))
print(paquete2.subpaquete1.Dividir(56, 8))
print(paquete2.subpaquete2.Potencia(9, 3))
print(paquete2.subpaquete2.Raiz(36))