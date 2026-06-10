print("--- EJERCICIO 1 ---")
class EmpleadoEmpresa():
    total_empleados = 0
    salario_minimo = 1000
    empresa = "TechCorp"
    def __init__(self, nombre, edad, salario, departamento, anos_experiencia):
        self.nombre = nombre
        self.edad = edad
        if salario < EmpleadoEmpresa.salario_minimo:
            self.salario = EmpleadoEmpresa.salario_minimo
        else:
            self.salario = salario
        self.departamento = departamento
        self.anos_experiencia = anos_experiencia
        EmpleadoEmpresa.total_empleados += 1

    def aumentar_salario(self, porcentaje):
        self.salario += self.salario * porcentaje / 100

    def cambiar_departamento(self, nuevo_dept):
        self.departamento = nuevo_dept
    
    def cumplir_anos(self):
        self.edad += 1
        self.anos_experiencia += 1

    def calcular_salario_anual(self):
        print("Salario anual:", self.salario * 12)

    def es_senior(self):
        if self.anos_experiencia > 5:
            return True
        else:
            return False
    
    def get_info_completa(self):
        return f"Nombre: {self.nombre}, edad: {self.edad}, salario: {self.salario}, departamento: {self.departamento}, años de experiencia: {self.anos_experiencia}"

    @classmethod
    def empleados_registrados(cls):
        return cls.total_empleados
    
    @classmethod
    def actualizar_salario_minimo(cls, nuevo_salario_minimo):
        cls.salario_minimo = nuevo_salario_minimo

e1 = EmpleadoEmpresa("Ethan", 19, 1800, "IT", 1)
print(e1.get_info_completa())
e1.aumentar_salario(10)
e1.cambiar_departamento("Marketing")
e1.cumplir_anos()
print(e1.get_info_completa())
print("Es senior:", e1.es_senior())
e1.calcular_salario_anual()
e2 = EmpleadoEmpresa("Marcos", 40, 900, "RRHH", 6)
print(e2.get_info_completa())
print("Es senior:", e2.es_senior())
EmpleadoEmpresa.actualizar_salario_minimo(1200)
e3 = EmpleadoEmpresa("Borja", 22, 500, "Finanzas", 1)
print(e3.get_info_completa())
print(EmpleadoEmpresa.empleados_registrados())

print("\n--- EJERCICIO 2 ---")
class Articulo():
    contador_articulos = 0
    iva = 0.21
    def __init__(self, nombre, precio, stock, categoria):
        Articulo.contador_articulos += 1
        self.codigo = f"ART{Articulo.contador_articulos:03d}"
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        self.categoria = categoria

    def vender(self, cantidad):
        if self.stock > 0 and self.stock - cantidad >= 0:
            self.stock -= cantidad
            return True
        else:
            return False
    
    def reabastecer(self, cantidad):
        self.stock += cantidad

    def calcular_valor_inventario(self):
        return f"Valor inventario {self.codigo}: {self.precio * self.stock}"
    
    def calcular_precio_con_iva(self):
        return f"Precio con IVA {self.codigo}: {self.precio * (1 + Articulo.iva)}"
    
    def aplicar_descuento(self, porcentaje):
        self.precio -= self.precio * porcentaje / 100

    def necesita_reabastecimiento(self):
        if self.stock < 5:
            return True
        else:
            return False
        
    def obtener_info(self):
        return f"Código: {self.codigo}, producto: {self.nombre}, precio: {self.precio}, stock: {self.stock}, categoria: {self.categoria}"
    
    @classmethod
    def total_articulos(cls):
        return cls.contador_articulos
    
a1 = Articulo("Articulo 1", 1200, 8, "Tecnología")
a2 = Articulo("Articulo 2", 25, 3, "Periféricos")
a3 = Articulo("Articulo 3", 50, 12, "Ropa")
a4 = Articulo("Articulo 4", 60, 2, "Accesorios")
a5 = Articulo("Articulo 5", 10, 15, "Cables")
a6 = Articulo("Articulo 6", 350, 6, "Tecnología")
a7 = Articulo("Articulo 7", 20, 50, "Accesorios")
a8 = Articulo("Articulo 8", 35, 4, "Ropa")

print("\n-ARTÍCULOS-")
print(a1.obtener_info())
print(a2.obtener_info())
print(a3.obtener_info())
print(a4.obtener_info())
print(a5.obtener_info())
print(a6.obtener_info())
print(a7.obtener_info())
print(a8.obtener_info())

print("\n-VENTAS-")
print(f"{a1.codigo}: Venta exitosa, stock restante: {a1.stock}" if a1.vender(5) else f"{a1.codigo}: No se pueden comprar más unidades de las que hay en stock, stock restante: {a1.stock}")
print(f"{a2.codigo}: Venta exitosa, stock restante: {a2.stock}" if a2.vender(3) else f"{a2.codigo}: No se pueden comprar más unidades de las que hay en stock, stock restante: {a2.stock}")
print(f"{a3.codigo}: Venta exitosa, stock restante: {a3.stock}" if a3.vender(15) else f"{a3.codigo}: No se pueden comprar más unidades de las que hay en stock, stock restante: {a3.stock}")
print(f"{a4.codigo}: Venta exitosa, stock restante: {a4.stock}" if a4.vender(3) else f"{a4.codigo}: No se pueden comprar más unidades de las que hay en stock, stock restante: {a4.stock}")

print("\n-REABASTECIMIENTO-")
a1.reabastecer(1)
print(f"Stock restante: {a1.stock}")
a2.reabastecer(2)
print(f"Stock restante: {a2.stock}")
a3.reabastecer(3)
print(f"Stock restante: {a3.stock}")
a4.reabastecer(4)
print(f"Stock restante: {a4.stock}")

print("\n-VALOR INVENTARIO-")
print(a1.calcular_valor_inventario())
print(a2.calcular_valor_inventario())
print(a3.calcular_valor_inventario())
print(a4.calcular_valor_inventario())
print(a5.calcular_valor_inventario())
print(a6.calcular_valor_inventario())
print(a7.calcular_valor_inventario())
print(a8.calcular_valor_inventario())

print("\n-PRECIOS CON IVA-")
print(a1.calcular_precio_con_iva())
print(a2.calcular_precio_con_iva())
print(a3.calcular_precio_con_iva())
print(a4.calcular_precio_con_iva())
print(a5.calcular_precio_con_iva())
print(a6.calcular_precio_con_iva())
print(a7.calcular_precio_con_iva())
print(a8.calcular_precio_con_iva())

print("\n-DESCUENTOS-")
print(f"Precio sin descuento {a5.codigo}: {a5.precio}")
print(f"Precio sin descuento {a6.codigo}: {a6.precio}")
print(f"Precio sin descuento {a7.codigo}: {a7.precio}")
print(f"Precio sin descuento {a8.codigo}: {a8.precio}")
a5.aplicar_descuento(10)
a6.aplicar_descuento(15)
a7.aplicar_descuento(20)
a8.aplicar_descuento(25)
print(f"Precio con descuento {a5.codigo}: {a5.precio}")
print(f"Precio con descuento {a6.codigo}: {a6.precio}")
print(f"Precio con descuento {a7.codigo}: {a7.precio}")
print(f"Precio con descuento {a8.codigo}: {a8.precio}")

print("\n-¿NECESITAN REABASTECIMIENTO?-")
print(f"{a1.codigo}:", a1.necesita_reabastecimiento())
print(f"{a2.codigo}:", a2.necesita_reabastecimiento())
print(f"{a3.codigo}:", a3.necesita_reabastecimiento())
print(f"{a4.codigo}:", a4.necesita_reabastecimiento())
print(f"{a5.codigo}:", a5.necesita_reabastecimiento())
print(f"{a6.codigo}:", a6.necesita_reabastecimiento())
print(f"{a7.codigo}:", a7.necesita_reabastecimiento())
print(f"{a8.codigo}:", a8.necesita_reabastecimiento())

print("\n-TOTAL ARTÍCULOS-")
print(Articulo.total_articulos())

print("\n-- EJERCICIO 3 --")
class Curso():
    total_cursos = 0
    universidad = "Universidad Nacional"
    def __init__(self, nombre_curso, codigo_curso, creditos, capacidad_maxima, profesor):
        self.nombre_curso = nombre_curso
        self.codigo_curso = codigo_curso
        self.creditos = creditos
        self.estudiantes_inscritos = []
        self.capacidad_maxima = capacidad_maxima
        self.profesor = profesor
        Curso.total_cursos += 1

    def inscribir_estudiante(self, nombre_estudiante):
        if len(self.estudiantes_inscritos) < self.capacidad_maxima:
            self.estudiantes_inscritos.append(nombre_estudiante)
            print(f"Estudiante {nombre_estudiante} inscrito en el curso {self.codigo_curso}")
        else:
            print(f"No se ha podido agregar al estudiante {nombre_estudiante} al curso {self.codigo_curso}, capacidad máxima superada ({self.capacidad_maxima})")

    def retirar_estudiante(self, nombre_estudiante):
        if nombre_estudiante in self.estudiantes_inscritos:
            self.estudiantes_inscritos.remove(nombre_estudiante)
            print(f"{nombre_estudiante} eliminado del curso {self.codigo_curso}")
        else:
            print(f"{nombre_estudiante} no se encuentra inscrito en el curso {self.codigo_curso}")

    def obtener_cantidad_inscritos(self):
        return f"📝 Estudiantes inscritos en el curso {self.codigo_curso}: {len(self.estudiantes_inscritos)}/{self.capacidad_maxima}"
    
    def esta_lleno(self):
        if len(self.estudiantes_inscritos) == self.capacidad_maxima:
            return True
        else:
            return False
        
    def obtener_cupos_disponibles(self):
        return f"💺 Cupos disponibles: {self.capacidad_maxima - len(self.estudiantes_inscritos)}"
    
    def listar_estudiantes(self):
        print(f"👨‍🎓 Estudiantes del curso {self.codigo_curso}:")
        for indice, estudiante in enumerate(self.estudiantes_inscritos, 1):
            print(f"        {indice}.- {estudiante}")
        if len(self.estudiantes_inscritos) == 0:
            print(f"        No hay estudiantes inscritos")

    def calcular_porcentaje_ocupacion(self):
        return f"📈 Porcentaje de ocupación: {round((len(self.estudiantes_inscritos) / self.capacidad_maxima) * 100, 2)} %"
    
    def cambiar_profesor(self, profesor):
        self.profesor = profesor
        print(f"Profesor del curso {self.codigo_curso}: {self.profesor}")

    @classmethod
    def total_cursos_activos(cls):
        return cls.total_cursos
    
    @classmethod
    def cambiar_universidad(cls, nueva_uni):
        cls.universidad = nueva_uni

c1 = Curso("Curso 1", 1, 4, 3, "Profesor Macias")
c2 = Curso("Curso 2", 2, 4, 5, "Profesor Núñez")
c3 = Curso("Curso 3", 3, 5, 4, "Profesor Rincón")
c4 = Curso("Curso 4", 4, 6, 6, "Profesor Benítez")

print("\n-INSCRIBIR ESTUDIANTES-")
print("\n✅ Estudiantes inscritos:")
c1.inscribir_estudiante("estudiante1")
c1.inscribir_estudiante("estudiante2")
c1.inscribir_estudiante("estudiante3")
c1.listar_estudiantes()
c2.inscribir_estudiante("estudiante1")
c2.inscribir_estudiante("estudiante2")
c2.inscribir_estudiante("estudiante3")
c2.inscribir_estudiante("estudiante4")
c2.inscribir_estudiante("estudiante5")
c2.listar_estudiantes()
c3.inscribir_estudiante("estudiante1")
c3.inscribir_estudiante("estudiante2")
c3.inscribir_estudiante("estudiante3")
c3.inscribir_estudiante("estudiante4")
c3.listar_estudiantes()
print("\n❌ Estudiantes no inscritos:")
c1.inscribir_estudiante("estudiante4")
c2.inscribir_estudiante("estudiante6")
c3.inscribir_estudiante("estudiante5")

print("\n-RETIRAR ESTUDIANTES-")
print("\n✅ Estudiantes retirados:")
c1.retirar_estudiante("estudiante3")
c1.listar_estudiantes()
c2.retirar_estudiante("estudiante3")
c2.retirar_estudiante("estudiante4")
c2.retirar_estudiante("estudiante5")
c2.listar_estudiantes()
print("\n❌ Estudiantes no retirados:")
c1.retirar_estudiante("estudiante4")
c2.retirar_estudiante("estudiante6")
c3.retirar_estudiante("estudiante5")

print("\n-REPORTE-")
print("🔢 Total de cursos:", Curso.total_cursos)
print()
if c1.esta_lleno():
    print(f"📚 {Curso.universidad} - {c1.nombre_curso}, ({c1.codigo_curso}) - COMPLETO🔴")
else:
    print(f"📚 {Curso.universidad} - {c1.nombre_curso} ({c1.codigo_curso}) - DISPONIBLE🟢")
print(f"👨‍🏫 Profesor: {c1.profesor}")
print(c1.obtener_cantidad_inscritos())
c1.listar_estudiantes()
print(c1.calcular_porcentaje_ocupacion())
print(c1.obtener_cupos_disponibles())

print()
if c2.esta_lleno():
    print(f"📚 {Curso.universidad} - {c2.nombre_curso}, ({c2.codigo_curso}) - COMPLETO🔴")
else:
    print(f"📚 {Curso.universidad} - {c2.nombre_curso} ({c2.codigo_curso}) - DISPONIBLE🟢")
print(f"👨‍🏫 Profesor: {c2.profesor}")
print(c2.obtener_cantidad_inscritos())
c2.listar_estudiantes()
print(c2.calcular_porcentaje_ocupacion())
print(c2.obtener_cupos_disponibles())

print()
if c3.esta_lleno():
    print(f"📚 {Curso.universidad} - {c3.nombre_curso}, ({c3.codigo_curso}) - COMPLETO🔴")
else:
    print(f"📚 {Curso.universidad} - {c3.nombre_curso} ({c3.codigo_curso}) - DISPONIBLE🟢")
print(f"👨‍🏫 Profesor: {c3.profesor}")
print(c3.obtener_cantidad_inscritos())
c3.listar_estudiantes()
print(c3.calcular_porcentaje_ocupacion())
print(c3.obtener_cupos_disponibles())

c4.cambiar_profesor("Profesor Carrasquilla")
Curso.cambiar_universidad("URJC")
print()
if c4.esta_lleno():
    print(f"📚 {Curso.universidad} - {c4.nombre_curso}, ({c4.codigo_curso}) - COMPLETO🔴")
else:
    print(f"📚 {Curso.universidad} - {c4.nombre_curso} ({c4.codigo_curso}) - DISPONIBLE🟢")
print(f"👨‍🏫 Profesor: {c4.profesor}")
print(c4.obtener_cantidad_inscritos())
c4.listar_estudiantes()
print(c4.calcular_porcentaje_ocupacion())
print(c4.obtener_cupos_disponibles())


print("\n--- EJERCICIO 4 ---")
class CuentaBancaria():
    contador_cuentas = 1000000000
    tasa_interes_mensual = 0.005
    comision_retiro = 2.50
    def __init__(self, titular, saldo_inicial):
        CuentaBancaria.contador_cuentas += 1
        self.numero_cuenta = CuentaBancaria.contador_cuentas
        self.titular = titular
        self.saldo = saldo_inicial
        self.transacciones = []
        self.transacciones.append({
            "tipo": "Depósito inicial",
            "cantidad": saldo_inicial,
            "saldo_resultante": self.saldo
        })

    def depositar(self, cantidad):
        self.saldo += cantidad
        self.transacciones.append({
            "tipo": "Depósito",
            "cantidad": cantidad,
            "saldo_resultante": self.saldo
        })
        return f"✅ Depositados: {cantidad:.2f}€, saldo actual: {self.saldo:.2f}€"
    
    def retirar(self, cantidad):
        cantidad_total = cantidad + CuentaBancaria.comision_retiro
        if self.saldo >= cantidad_total:
            self.saldo -= cantidad_total
            self.transacciones.append({
                'tipo': 'Retiro',
                'cantidad': -cantidad,
                'comision': -CuentaBancaria.comision_retiro,
                'saldo_resultante': self.saldo
            })
            print(f"✅ Retirados {cantidad:.2f}€, saldo actual: {self.saldo:.2f}€")
            return True
        else:
            print(f"❌ Saldo insuficiente para retirar: {self.saldo:.2f}€")
            return False
        
    def transferir(self, cuenta_destino, cantidad):
        cantidad_total = cantidad + CuentaBancaria.comision_retiro
        if self.saldo >= cantidad_total:
            self.saldo -= cantidad_total
            self.transacciones.append({
                'tipo': 'Transferencia enviada',
                'cantidad': -cantidad,
                'comision': -CuentaBancaria.comision_retiro,
                'destino': cuenta_destino.titular,
                'saldo_resultante': self.saldo
            })
            cuenta_destino.saldo += cantidad
            cuenta_destino.transacciones.append({
                "tipo": "Transferencia recibida",
                "cantidad": cantidad,
                "origen": self.titular,
                "saldo_resultante": cuenta_destino.saldo
            })
            print(f"✅ Transferidos {cantidad}€ desde {self.titular} ({self.saldo:.2f}€) a {cuenta_destino.titular} ({cuenta_destino.saldo:.2f}€)")
            return True
        else:
            print(f"❌ Saldo insuficiente para transferir: {self.saldo:.2f}")
            return False
        
    def aplicar_intereses(self):
        interes = self.saldo * CuentaBancaria.tasa_interes_mensual
        self.saldo += interes
        self.transacciones.append({
            "tipo": "Interés",
            "cantidad": interes,
            "tasa": CuentaBancaria.tasa_interes_mensual * 100,
            "saldo_resultante": self.saldo
        })
        print(f"💰 Intereses aplicados: {interes:.2f}€ ({CuentaBancaria.tasa_interes_mensual * 100}%) | Nuevo saldo: {self.saldo:.2f}€ - {self.titular}")
    
    def mostrar_historial(self):
        print(f"📋 HISTORIAL DE TRANSACCIONES")
        print(f"{'='*70}")
        print(f"Cuenta: {self.numero_cuenta} | Titular: {self.titular}")
        print(f"{'='*70}")
        
        if not self.transacciones:
            print("No hay transacciones registradas.")
        else:
            for i, transaccion in enumerate(self.transacciones, 1):
                print(f"\n{i}. {transaccion['tipo']}")
                print(f"   Cantidad: {transaccion['cantidad']:+.2f}€")
                
                if 'comision' in transaccion:
                    print(f"   Comisión: {transaccion['comision']:+.2f}€")
                if 'destino' in transaccion:
                    print(f"   Destino: {transaccion['destino']}")
                if 'origen' in transaccion:
                    print(f"   Origen: {transaccion['origen']}")
                if 'tasa' in transaccion:
                    print(f"   Tasa: {transaccion['tasa']:.3f}%")
                
                print(f"   Saldo resultante: {transaccion['saldo_resultante']:.2f}€")
        
        print(f"\n{'='*70}")
        print(f"💵 SALDO FINAL: {self.saldo:.2f}€")
        print(f"{'='*70}\n")
    
    def obtener_saldo(self):
        return self.saldo

    def contar_transacciones(self):
        return len(self.transacciones)
    
    def calcular_total_depositado(self):
        total = 0
        for transaccion in self.transacciones:
            if transaccion["tipo"] in ["Depósito", "Depósito inicial", "Transferencia recibida"]:
                total += transaccion["cantidad"]
            return total
        
    @classmethod
    def obtener_total_cuentas(cls):
        return cls.contador_cuentas - 1000000000
    
print("\n" + "="*70)
print("🏦 SISTEMA DE CUENTAS BANCARIAS")
print("="*70)

print("\n=== CREANDO CUENTAS ===")
cuenta1 = CuentaBancaria("Ana Martínez", 5000)
print(f"✅ Cuenta creada: {cuenta1.numero_cuenta} - {cuenta1.titular} - Saldo inicial: {cuenta1.saldo:.2f}€")

cuenta2 = CuentaBancaria("Carlos López", 3000)
print(f"✅ Cuenta creada: {cuenta2.numero_cuenta} - {cuenta2.titular} - Saldo inicial: {cuenta2.saldo:.2f}€")

cuenta3 = CuentaBancaria("María Rodríguez", 10000)
print(f"✅ Cuenta creada: {cuenta3.numero_cuenta} - {cuenta3.titular} - Saldo inicial: {cuenta3.saldo:.2f}€")

print(f"\n📊 Total de cuentas creadas: {CuentaBancaria.obtener_total_cuentas()}")
print("\n" + "="*70)
print("💵 REALIZANDO DEPÓSITOS")

cuenta1.depositar(1500)
print(f"✅ {cuenta1.titular} - Saldo: {cuenta1.saldo:.2f}€")
cuenta2.depositar(2000)
print(f"✅ {cuenta2.titular} - Saldo: {cuenta2.saldo:.2f}€")
cuenta3.depositar(500)
print(f"✅ {cuenta3.titular} - Saldo: {cuenta3.saldo:.2f}€")
print("="*70)

print("💸 REALIZANDO RETIROS")
cuenta1.retirar(1000)
print(f"✅ {cuenta1.titular} - Saldo: {cuenta1.saldo:.2f}€")
cuenta2.retirar(500)
print(f"✅ {cuenta2.titular} - Saldo: {cuenta2.saldo:.2f}€")
cuenta3.retirar(15000)
cuenta3.retirar(2000)
print(f"✅ {cuenta3.titular} - Saldo: {cuenta3.saldo:.2f}€")
print("="*70)

print("\n" + "="*70)
print("🔄 REALIZANDO TRANSFERENCIAS")
cuenta1.transferir(cuenta2, 800)
cuenta3.transferir(cuenta1, 1500)
cuenta2.transferir(cuenta3, 5000)
print(f"✅ {cuenta1.titular} - Saldo: {cuenta1.saldo:.2f}€")
print(f"✅ {cuenta2.titular} - Saldo: {cuenta2.saldo:.2f}€")
print(f"✅ {cuenta3.titular} - Saldo: {cuenta3.saldo:.2f}€")
print("="*70)

print("💰 APLICANDO INTERESES MENSUALES")
print("="*70)
print(f"Tasa de interés mensual: {CuentaBancaria.tasa_interes_mensual * 100}%")
cuenta1.aplicar_intereses()
cuenta2.aplicar_intereses()
cuenta3.aplicar_intereses()
print("="*70)

cuenta1.mostrar_historial()
cuenta2.mostrar_historial()
cuenta3.mostrar_historial()

print("\n--- EJERCICIO 5 ---")
class Proyecto():
    total_proyectos = 0
    estados_validos = ["Planificación", "En Progreso", "Completado", "Cancelado"]
    def __init__(self, nombre_proyecto, fecha_inicio, presupuesto, estado="Planificación"):
        self.nombre_proyecto = nombre_proyecto
        self.fecha_inicio = fecha_inicio
        self.presupuesto = presupuesto
        self.gastos = []
        if estado in Proyecto.estados_validos:
            self.estado = estado
        else:
            self.estado = "Planificación"
        self.miembros_equipo = []
        Proyecto.total_proyectos += 1

    def registrar_gasto(self, concepto, monto):
        gastos_totales = sum(gasto["monto"] for gasto in self.gastos)
        presupuesto_restante = self.presupuesto - gastos_totales
        if monto <= presupuesto_restante:
            self.gastos.append({
                "concepto": concepto,
                "monto": monto
            })
            print(f"✅ Gasto registrado: {concepto} - {monto}€")
            return True
        else:
            print(f"❌ El monto ({monto}€) excede del presupuesto restante ({presupuesto_restante}€)")
            return False
        
    def calcular_presupuesto_restante(self):
        return self.presupuesto - self.calcular_gastos_totales()
    
    def calcular_gastos_totales(self):
        return sum(gasto["monto"] for gasto in self.gastos)
    
    def cambiar_estado(self, nuevo_estado):
        if nuevo_estado in Proyecto.estados_validos:
            self.estado = nuevo_estado
            print(f"✅ {self.nombre_proyecto} cambia a {nuevo_estado}")
        else:
            print(f"❌ El estado '{nuevo_estado}' no es válido (estados válidos: {Proyecto.estados_validos})")

    def agregar_miembro(self, nombre):
        if nombre in self.miembros_equipo:
            print(f"⚠️ {nombre} ya se encuentra en el proyecto {self.nombre_proyecto}")
        else:
            self.miembros_equipo.append(nombre)
            print(f"📝 {nombre} agregado al proyecto {self.nombre_proyecto}")

    def remover_miembro(self, nombre):
        if nombre in self.miembros_equipo:
            self.miembros_equipo.remove(nombre)
            print(f"🗑️  {nombre} eliminado del proyecto {self.nombre_proyecto}")
        else:
            print(f"❌ {nombre} no se encuentra en el proyecto {self.nombre_proyecto}")
    
    def obtener_porcentaje_gastado(self):
        return (self.calcular_gastos_totales() / self.presupuesto) * 100
    
    def esta_sobre_presupuesto(self):
        if self.calcular_gastos_totales() > self.presupuesto:
            return True
        
    def obtener_gasto_mayor(self):
        return max(self.gastos, key=lambda gasto: gasto["monto"])
    
    def generar_reporte(self):
        print("="*70)
        print("📊 REPORTE")
        print("="*70)

        print(f"\nℹ️  INFORMACIÓN GENERAL")
        print(f"Proyecto: {self.nombre_proyecto}")
        print(f"Fecha inicio: {self.fecha_inicio}")
        print(f"Estado: {self.estado}")

        print(f"\n👥 MIEMBROS DEL EQUIPO")
        print(f"Miembros totales: {len(self.miembros_equipo)}")
        if len(self.miembros_equipo) > 0:
            for index, miembro in enumerate(self.miembros_equipo, 1):
                print(f"    {index}.- {miembro}")
        else:
            print(f"No hay miembros en el proyecto {self.nombre_proyecto}")

        print(f"\n💰 INFORMACIÓN FINANCIERA")
        print(f"Presupuesto: {self.presupuesto:,.2f}€")
        print(f"Gastos totales: {self.calcular_gastos_totales():,.2f}€")
        print(f"Presupuesto restante: {self.calcular_presupuesto_restante():,.2f}€")
        print(f"Porcentaje usado: {self.obtener_porcentaje_gastado():,.2f}%")

        if self.esta_sobre_presupuesto():
            exceso = self.calcular_gastos_totales() - self.presupuesto
            print(f"Estado:🔴 SOBRE PRESUPUESTO (Exceso: {exceso:,.2f}€)")
        elif self.obtener_porcentaje_gastado() >= 90:
            print(f"Estado:🟠 CRÍTICO (>90%)")
        elif self.obtener_porcentaje_gastado() >= 70:
            print(f"Estado:🟡 ALERTA (>70%)")
        else:
            print(f"Estado:🟢 SALUDABLE")

        print(f"\n💸 DETALLE DE GASTOS")
        if self.gastos:
            print(f"    Total de gastos registrados: {len(self.gastos)}")
            print(f"\n   {'#':<4} {'Concepto':<25} {'Monto':>15}")
            print(f"   {'-'*4} {'-'*25} {'-'*15}")
            for index, gasto in enumerate(self.gastos, 1):
                print(f"   {index:<4} {gasto['concepto']:<25} {gasto['monto']:>13,.2f}€")
            gasto_mayor = self.obtener_gasto_mayor()
            if gasto_mayor:
                print(f"\n   📈 Gasto mayor: {gasto_mayor['concepto']} ({gasto_mayor['monto']:,.2f}€)")
        else:
            print(f"   No hay gastos registrados")

        print(f"\n{'='*70}\n")

    @classmethod
    def proyectos_activos(cls):
        return cls.total_proyectos
    
print("\n" + "="*70)
print("🏗️  SISTEMA DE GESTIÓN DE PROYECTOS")
print("="*70)

print("\n📝 CREANDO PROYECTOS...\n")

p1 = Proyecto("Desarrollo Web E-commerce", "2025-01-15", 25000, "Planificación")
print(f"✅ Proyecto creado: {p1.nombre_proyecto}")

p2 = Proyecto("App Móvil Delivery", "2025-02-01", 15000, "Planificación")
print(f"✅ Proyecto creado: {p2.nombre_proyecto}")

p3 = Proyecto("Sistema CRM Empresarial", "2025-03-10", 40000, "Planificación")
print(f"✅ Proyecto creado: {p3.nombre_proyecto}")

print(f"\n📊 Total de proyectos activos: {Proyecto.total_proyectos}")

print("\n" + "="*70)
print("👥 FORMANDO EQUIPOS")
print("="*70 + "\n")

print("--- Proyecto 1: Desarrollo Web E-commerce ---")
p1.agregar_miembro("Ana Martínez")
p1.agregar_miembro("Carlos López")
p1.agregar_miembro("María Rodríguez")
p1.agregar_miembro("Ana Martínez")

print("\n--- Proyecto 2: App Móvil Delivery ---")
p2.agregar_miembro("Juan Pérez")
p2.agregar_miembro("Laura Gómez")
p2.agregar_miembro("Pedro Sánchez")
p2.agregar_miembro("Sofía Torres")

print("\n--- Proyecto 3: Sistema CRM Empresarial ---")
p3.agregar_miembro("Diego Ramírez")
p3.agregar_miembro("Isabel Fernández")
p3.agregar_miembro("Miguel Castro")
p3.agregar_miembro("Elena Morales")
p3.agregar_miembro("Roberto Silva")

print("\n" + "="*70)
print("🔄 INICIANDO PROYECTOS")
print("="*70 + "\n")

p1.cambiar_estado("En Progreso")
p2.cambiar_estado("En Progreso")
p3.cambiar_estado("En Progreso")

print("\n" + "="*70)
print("💸 PROYECTO 1: Registrando gastos")
print("="*70 + "\n")

p1.registrar_gasto("Desarrollo Frontend", 8000)
p1.registrar_gasto("Desarrollo Backend", 7000)
p1.registrar_gasto("Diseño UI/UX", 4500)
p1.registrar_gasto("Infraestructura Cloud", 3200)
p1.registrar_gasto("Testing QA", 2800)
p1.registrar_gasto("Marketing Digital", 5000)

print(f"\n📊 Estado del Proyecto 1:")
print(f"   Gastos totales: {p1.calcular_gastos_totales():,.2f}€")
print(f"   Presupuesto restante: {p1.calcular_presupuesto_restante():,.2f}€")
print(f"   Porcentaje usado: {p1.obtener_porcentaje_gastado():.2f}%")
print(f"   ¿Sobre presupuesto?: {p1.esta_sobre_presupuesto()}")

print("\n" + "="*70)
print("💸 PROYECTO 2: Registrando gastos")
print("="*70 + "\n")

p2.registrar_gasto("Desarrollo iOS", 5500)
p2.registrar_gasto("Desarrollo Android", 5500)
p2.registrar_gasto("Backend API", 4000)
p2.registrar_gasto("Diseño", 2500)

print("\n⚠️  Intentando agregar gastos que exceden el presupuesto...")
p2.registrar_gasto("Publicidad", 3000)

print("\n🔧 Agregando gastos de emergencia (sin validación):")
p2.gastos.append({'concepto': 'Servidores Adicionales', 'monto': 2000})
print(f"✅ Gasto forzado: Servidores Adicionales - 2,000.00€")
p2.gastos.append({'concepto': 'Licencias Software', 'monto': 1500})
print(f"✅ Gasto forzado: Licencias Software - 1,500.00€")

print(f"\n📊 Estado del Proyecto 2:")
print(f"   Gastos totales: {p2.calcular_gastos_totales():,.2f}€")
print(f"   Presupuesto restante: {p2.calcular_presupuesto_restante():,.2f}€")
print(f"   Porcentaje usado: {p2.obtener_porcentaje_gastado():.2f}%")
print(f"   ¿Sobre presupuesto?: {p2.esta_sobre_presupuesto()}")
if p2.esta_sobre_presupuesto():
    exceso = p2.calcular_gastos_totales() - p2.presupuesto
    print(f"   🔴 EXCESO: {exceso:,.2f}€")

print("\n" + "="*70)
print("💸 PROYECTO 3: Registrando gastos")
print("="*70 + "\n")

p3.registrar_gasto("Análisis y Diseño", 8000)
p3.registrar_gasto("Desarrollo Módulo Ventas", 12000)
p3.registrar_gasto("Desarrollo Módulo CRM", 10000)
p3.registrar_gasto("Integración ERP", 6000)
p3.registrar_gasto("Capacitación", 2500)

print(f"\n📊 Estado del Proyecto 3:")
print(f"   Gastos totales: {p3.calcular_gastos_totales():,.2f}€")
print(f"   Presupuesto restante: {p3.calcular_presupuesto_restante():,.2f}€")
print(f"   Porcentaje usado: {p3.obtener_porcentaje_gastado():.2f}%")
print(f"   ¿Sobre presupuesto?: {p3.esta_sobre_presupuesto()}")

print("\n" + "="*70)
print("👥 GESTIÓN DE EQUIPOS")
print("="*70 + "\n")

print("--- Removiendo miembros del Proyecto 1 ---")
p1.remover_miembro("Carlos López")
p1.remover_miembro("Pedro García")

print("\n--- Agregando miembro al Proyecto 2 ---")
p2.agregar_miembro("Carmen Ruiz")

print("\n--- Removiendo miembro del Proyecto 3 ---")
p3.remover_miembro("Miguel Castro")

print("\n" + "="*70)
print("🔄 ACTUALIZANDO ESTADOS DE PROYECTOS")
print("="*70 + "\n")

print("--- Proyecto 1: Casi completado ---")
p1.cambiar_estado("Completado")

print("\n--- Proyecto 2: Problemas presupuestarios ---")
p2.cambiar_estado("Cancelado")

print("\n--- Proyecto 3: Continúa en progreso ---")
p3.cambiar_estado("En Progreso")

print("\n" + "="*70)
print("📈 ANÁLISIS: GASTOS MAYORES DE CADA PROYECTO")
print("="*70 + "\n")

gasto_mayor_p1 = p1.obtener_gasto_mayor()
if gasto_mayor_p1:
    print(f"Proyecto 1: {gasto_mayor_p1['concepto']} - {gasto_mayor_p1['monto']:,.2f}€")

gasto_mayor_p2 = p2.obtener_gasto_mayor()
if gasto_mayor_p2:
    print(f"Proyecto 2: {gasto_mayor_p2['concepto']} - {gasto_mayor_p2['monto']:,.2f}€")

gasto_mayor_p3 = p3.obtener_gasto_mayor()
if gasto_mayor_p3:
    print(f"Proyecto 3: {gasto_mayor_p3['concepto']} - {gasto_mayor_p3['monto']:,.2f}€")

print("\n" + "="*70)
print("📋 GENERANDO REPORTES FINALES")
print("="*70)

p1.generar_reporte()
p2.generar_reporte()
p3.generar_reporte()

print("\n--- EJERCICIO 6 ---")
from datetime import datetime, timedelta
class Libro():
    biblioteca_nombre = "Biblioteca municipal"
    dias_prestamo_maximo = 14
    total_libros = 0
    libros_prestados_actualmente = 0
    def __init__(self, titulo, autor, isbn):
        self.veces_prestado = 0
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = True
        self.usuario_actual = None
        self.veces_prestado = 0
        self.prestamos_historico = []
        Libro.total_libros += 1
    
    def prestar(self, nombre_usuario):
        if not self.disponible:
            print(f"❌ {self.titulo} no está disponible (prestado a {self.usuario_actual})")
            return False
        self.usuario_actual = nombre_usuario
        self.disponible = False
        self.veces_prestado += 1
        fecha_prestamo = datetime.now().strftime("%d-%m-%Y")
        fecha_limite = (datetime.now() + timedelta(days=Libro.dias_prestamo_maximo)).strftime("%d-%m-%Y")
        self.prestamos_historico.append({
            "usuario": nombre_usuario,
            "fecha_prestamo": fecha_prestamo,
            "fecha_devolucion": None
        })
        Libro.libros_prestados_actualmente += 1
        print(f"✅ {self.titulo} prestado a {self.usuario_actual} desde {fecha_prestamo} hasta {fecha_limite}")
        return True
    
    def devolver(self):
        if not self.disponible:
            if self.prestamos_historico:
                self.prestamos_historico[-1]['fecha_devolucion'] = datetime.now().strftime("%d-%m-%Y")
            usuario_anterior = self.usuario_actual
            self.usuario_actual = None
            self.disponible = True
            Libro.libros_prestados_actualmente -= 1
            print(f"✅ {self.titulo} devuelto por {usuario_anterior}")
            return True
        else:
            print(f"❌ {self.titulo} no se encuentra prestado")
            return False
        
    def esta_disponible(self):
        return self.disponible
    
    def obtener_info_prestamo(self):
        if not self.disponible:
            print(f"❌ {self.titulo} está prestado a {self.usuario_actual}")
        else:
            print(f"✅ {self.titulo} se encuentra disponible")

    def es_popular(self):
        if self.veces_prestado > 5:
            return True
        else:
            return False
        
    def obtener_historial(self):
        if self.prestamos_historico:
            print(f"Historial de préstamos de {self.titulo}:")
            for index, prestamo in enumerate(self.prestamos_historico):
                print(f"    {index}.- {prestamo}")
        else:
            print(f"{self.titulo} aún no ha sido prestado")

    @classmethod
    def libros_en_prestamo(cls):
        return cls.libros_prestados_actualmente
    
    @classmethod
    def cambiar_dias_prestamo(cls, nuevos_dias):
        cls.dias_prestamo_maximo = nuevos_dias

    @classmethod
    def porcentaje_prestados(cls):
        return (cls.libros_prestados_actualmente / cls.total_libros) * 100
    
print("\n" + "="*80)
print("📚 SISTEMA DE GESTIÓN DE BIBLIOTECA MUNICIPAL")
print("="*80)

print("\n--- 📖 CREANDO COLECCIÓN DE LIBROS ---\n")

libro1 = Libro("1984", "George Orwell", "978-0451524935")
print(f"✅ Creado: {libro1.titulo} - {libro1.autor}")

libro2 = Libro("Don Quijote de la Mancha", "Miguel de Cervantes", "978-8424936464")
print(f"✅ Creado: {libro2.titulo} - {libro2.autor}")

libro3 = Libro("Cien años de soledad", "Gabriel García Márquez", "978-0307474728")
print(f"✅ Creado: {libro3.titulo} - {libro3.autor}")

libro4 = Libro("El principito", "Antoine de Saint-Exupéry", "978-0156012195")
print(f"✅ Creado: {libro4.titulo} - {libro4.autor}")

libro5 = Libro("Harry Potter y la piedra filosofal", "J.K. Rowling", "978-0439708180")
print(f"✅ Creado: {libro5.titulo} - {libro5.autor}")

libro6 = Libro("Orgullo y prejuicio", "Jane Austen", "978-0141439518")
print(f"✅ Creado: {libro6.titulo} - {libro6.autor}")

libro7 = Libro("El señor de los anillos", "J.R.R. Tolkien", "978-0544003415")
print(f"✅ Creado: {libro7.titulo} - {libro7.autor}")

libro8 = Libro("Crimen y castigo", "Fiódor Dostoyevski", "978-0486415871")
print(f"✅ Creado: {libro8.titulo} - {libro8.autor}")

libros = [libro1, libro2, libro3, libro4, libro5, libro6, libro7, libro8]

print(f"\n📊 Total de libros en la biblioteca: {Libro.total_libros}")

print("\n" + "="*80)
print("🔄 SIMULANDO ACTIVIDAD DE BIBLIOTECA")
print("="*80)

print("\n--- 📅 SEMANA 1 ---\n")
libro1.prestar("Ana Martínez")
libro2.prestar("Carlos López")
libro3.prestar("María Rodríguez")
libro5.prestar("Juan Pérez")
libro7.prestar("Laura Gómez")

print(f"\n📊 Libros prestados: {Libro.libros_en_prestamo()}/{Libro.total_libros}")

print("\n--- 📅 SEMANA 2 ---\n")
libro1.devolver()
libro3.devolver()
libro5.devolver()

print()
libro1.prestar("Pedro Sánchez")
libro4.prestar("Sofía Torres")
libro6.prestar("Diego Ramírez")

print(f"\n📊 Libros prestados: {Libro.libros_en_prestamo()}/{Libro.total_libros}")

print("\n--- 📅 SEMANA 3 ---\n")
libro2.devolver()
libro4.devolver()
libro7.devolver()

print()
libro3.prestar("Isabel Fernández")
libro5.prestar("Miguel Castro")
libro8.prestar("Elena Morales")

print(f"\n📊 Libros prestados: {Libro.libros_en_prestamo()}/{Libro.total_libros}")

print("\n--- 📅 SEMANA 4 (Libro1 '1984' se vuelve muy popular) ---\n")
libro1.devolver()
print()
libro1.prestar("Roberto Silva")
libro1.devolver()
print()
libro1.prestar("Carmen Ruiz")
libro1.devolver()
print()
libro1.prestar("Antonio Vargas")
libro1.devolver()
print()
libro1.prestar("Lucía Moreno")

print(f"\n📊 Veces que '1984' ha sido prestado: {libro1.veces_prestado}")

print("\n--- 📅 SEMANA 5 (Libro5 'Harry Potter' también muy solicitado) ---\n")
libro5.devolver()
print()
libro5.prestar("Patricia Núñez")
libro5.devolver()
print()
libro5.prestar("Fernando Ortiz")
libro5.devolver()
print()
libro5.prestar("Gabriela Herrera")
libro5.devolver()
print()
libro5.prestar("Andrés Jiménez")

print(f"\n📊 Veces que 'Harry Potter' ha sido prestado: {libro5.veces_prestado}")

print("\n--- 📅 SEMANA 6 (Libro7 'El Señor de los Anillos' gana popularidad) ---\n")
libro6.devolver()
libro8.devolver()
print()
libro7.prestar("Natalia Vega")
libro7.devolver()
print()
libro7.prestar("Ricardo Paredes")
libro7.devolver()
print()
libro7.prestar("Valeria Mendoza")
libro7.devolver()
print()
libro7.prestar("Héctor Rojas")

print(f"\n📊 Veces que 'El Señor de los Anillos' ha sido prestado: {libro7.veces_prestado}")

print("\n" + "="*80)
print("⭐ IDENTIFICANDO LIBROS POPULARES (más de 5 préstamos)")
print("="*80 + "\n")

libros_populares = []
for libro in libros:
    if libro.es_popular():
        libros_populares.append(libro)
        print(f"⭐ {libro.titulo}")
        print(f"   Autor: {libro.autor}")
        print(f"   Veces prestado: {libro.veces_prestado}")
        print(f"   Estado: {'📕 Prestado a ' + libro.usuario_actual if not libro.disponible else '📗 Disponible'}")
        print()

if not libros_populares:
    print("📖 Ningún libro ha alcanzado el estatus de popular aún (>5 préstamos)\n")

print("="*80)
print("📕 LIBROS ACTUALMENTE PRESTADOS")
print("="*80 + "\n")

libros_prestados = [libro for libro in libros if not libro.disponible]

if libros_prestados:
    for i, libro in enumerate(libros_prestados, 1):
        print(f"{i}. 📕 {libro.titulo}")
        print(f"   Autor: {libro.autor}")
        print(f"   Prestado a: {libro.usuario_actual}")
        print(f"   ISBN: {libro.isbn}")
        print(f"   Total de préstamos: {libro.veces_prestado}")
        print()
else:
    print("✅ Todos los libros están disponibles\n")

print("="*80)
print("🏆 RANKING DE LIBROS MÁS PRESTADOS")
print("="*80 + "\n")

ranking = sorted(libros, key=lambda x: x.veces_prestado, reverse=True)

print(f"{'Pos':<5} {'Título':<40} {'Autor':<25} {'Préstamos':>10}")
print(f"{'-'*5} {'-'*40} {'-'*25} {'-'*10}")

for i, libro in enumerate(ranking, 1):
    titulo = libro.titulo[:38] + '..' if len(libro.titulo) > 40 else libro.titulo
    autor = libro.autor[:23] + '..' if len(libro.autor) > 25 else libro.autor
    emoji = "⭐" if libro.es_popular() else "📘"
    print(f"{emoji} {i:<3} {titulo:<40} {autor:<25} {libro.veces_prestado:>10}")

print("\n" + "="*80)
print("📋 HISTORIAL DETALLADO DE LIBROS POPULARES")
print("="*80)

for libro in libros_populares:
    libro.obtener_historial()

print("="*80)
print("📊 REPORTE FINAL - ESTADÍSTICAS GENERALES DE LA BIBLIOTECA")
print("="*80 + "\n")

total = Libro.total_libros
prestados = Libro.libros_en_prestamo()
disponibles = total - prestados
porcentaje = Libro.porcentaje_prestados()

total_prestamos = sum(libro.veces_prestado for libro in libros)
promedio_prestamos = total_prestamos / total if total > 0 else 0
libro_mas_prestado = max(libros, key=lambda x: x.veces_prestado)
libro_menos_prestado = min(libros, key=lambda x: x.veces_prestado)

print(f"🏛️  INFORMACIÓN GENERAL")
print(f"   Nombre: {Libro.biblioteca_nombre}")
print(f"   Días máximo de préstamo: {Libro.dias_prestamo_maximo} días")
print()

print(f"📚 INVENTARIO")
print(f"   Total de libros: {total}")
print(f"   Libros prestados: {prestados}")
print(f"   Libros disponibles: {disponibles}")
print(f"   Porcentaje en préstamo: {porcentaje:.2f}%")
print()

print(f"📊 ESTADÍSTICAS DE USO")
print(f"   Total de préstamos realizados: {total_prestamos}")
print(f"   Promedio de préstamos por libro: {promedio_prestamos:.2f}")
print(f"   Libros populares (>5 préstamos): {len(libros_populares)}")
print()

print(f"🏆 RÉCORDS")
print(f"   Libro más prestado:")
print(f"      📕 {libro_mas_prestado.titulo}")
print(f"      ⭐ {libro_mas_prestado.veces_prestado} préstamos")
print()
print(f"   Libro menos prestado:")
print(f"      📘 {libro_menos_prestado.titulo}")
print(f"      📊 {libro_menos_prestado.veces_prestado} préstamos")
print()

print(f"📈 ANÁLISIS")
if porcentaje > 75:
    print(f"   🟢 Excelente demanda - Más del 75% de libros en préstamo")
elif porcentaje > 50:
    print(f"   🟡 Buena demanda - Más del 50% de libros en préstamo")
elif porcentaje > 25:
    print(f"   🟠 Demanda moderada - {porcentaje:.1f}% de libros en préstamo")
else:
    print(f"   🔴 Baja demanda - Solo {porcentaje:.1f}% de libros en préstamo")
print()

if len(libros_populares) > 0:
    print(f"   ⭐ {len(libros_populares)} libro(s) ha(n) alcanzado estatus de popular")
    print(f"   💡 Considerar adquirir más copias de los títulos populares")
else:
    print(f"   📖 Ningún libro ha alcanzado estatus popular aún")
    print(f"   💡 Promover más la lectura en la comunidad")
print()

print(f"✅ LIBROS DISPONIBLES PARA PRÉSTAMO ({disponibles}):")
libros_disponibles = [libro for libro in libros if libro.disponible]
if libros_disponibles:
    for libro in libros_disponibles:
        print(f"   📗 {libro.titulo} - {libro.autor} ({libro.veces_prestado} préstamos)")
else:
    print(f"   ⚠️ No hay libros disponibles en este momento")

print("\n" + "="*80)
print("✅ FIN DEL REPORTE")
print("="*80 + "\n")

print("\n--- EJERCICIO 7---")
class Estudiante():
    contador_matriculas = 2024000
    calificacion_minima_aprobatoria = 6.0
    total_estudiantes = 0
    def __init__(self, nombre, semestre):
        Estudiante.total_estudiantes += 1
        self.nombre = nombre
        self.matricula = Estudiante.contador_matriculas + Estudiante.total_estudiantes
        self.calificaciones = {}
        self.semestre = semestre
    
    def agregar_materia(self, nombre_materia):
        self.calificaciones[nombre_materia] = []
        print(f"✅ Materia {nombre_materia} agregada para {self.nombre}")

    def registrar_calificacion(self, materia, calificacion):
        if calificacion < 0 or calificacion > 10:
            print(f"❌ Calificación no válida, debe estar entre 0 y 10")
            return False
        if materia not in self.calificaciones:
            print(f"⚠️ Materia '{materia}' no existe")
            return False
        self.calificaciones[materia].append(calificacion)
        print(f"✅ {materia}: {calificacion} ({self.nombre})")
        return True
    
    def calcular_promedio_materia(self, materia):
        if materia in self.calificaciones:
            return sum(self.calificaciones[materia]) / len(self.calificaciones[materia])
        elif len(self.calificaciones[materia] == 0):
            print(f"⚠️ La materia {materia} no tiene calificaciones")
        else:
            print(f"⚠️ La materia {materia} no existe")
            return None