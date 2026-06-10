print("--- EJERCICIO 4 ---")
class Videojuego:
    def __init__(self, titulo, plataforma, precio, unidades):
        self.titulo = titulo
        self.plataforma = plataforma
        self.precio = precio
        self.unidades = unidades

    def mostrar_detalle(self):
        print(f"Videojuego: {self.titulo} - Plataforma/s: {self.plataforma} - Precio: {self.precio}€ - Cantidad en stock: {self.unidades}")

    def aplicar_descuento(self, porcentaje):
        precio_anterior = self.precio
        self.precio -= self.precio * (porcentaje / 100)
        print(f"Precio anterior: {precio_anterior}€, precio con descuento: {self.precio}€")

    def vender(self, cantidad):
        stock_anterior = self.unidades
        if self.unidades >= cantidad:
            self.unidades -= cantidad
            print(f"Cantidad en stock anterior: {stock_anterior}, cantidad en stock actual: {self.unidades}")
        else:
            print(f"No hay suficientes unidades para vender")

v1 = Videojuego("RDR2", "PC, PlayStation, XBOX", 20, 10)
v1.aplicar_descuento(10)
v1.vender(20)
v1.vender(5)

print("\n--- EJERCICIO 5 ---")
class Estudiante:
    total_estudiantes = 0
    cuota_mensual = 120
    def __init__(self, nombre, idioma, nivel):
        self.nombre = nombre
        self.idioma = idioma
        self.nivel = nivel
        Estudiante.total_estudiantes += 1
    
    def mostrar_perfil(self):
        print(f"Nombre: {self.nombre} - Idioma: {self.idioma} - Nivel: {self.nivel}")
    
    @classmethod
    def mostrar_estadisticas(cls):
        print(f"Total de estudiantes: {cls.total_estudiantes}\nCuota mensual: {cls.cuota_mensual}")
    
    @classmethod
    def cambiar_cuota(cls, cuota_nueva):
        cls.cuota_mensual = cuota_nueva
        print(f"Cuota cambiada: {cuota_nueva}")
    
    @staticmethod
    def validar_nivel(nivel):
        niveles_validos = ["A1", "A2", "B1", "B2", "C1", "C2"]
        return nivel in niveles_validos
    
e1 = Estudiante("Ethan", "Ingles", "C1")
e1.mostrar_perfil()
Estudiante.mostrar_estadisticas()
print(Estudiante.validar_nivel("C1"))
print(Estudiante.validar_nivel("C4"))

print("\n--- EJERCICIO 6 ---")
class Paquete:
    def __init__(self, id_seguimiento, peso_kg, origen, destino):
        self.id_seguimiento = id_seguimiento
        self.peso_kg = peso_kg
        self.origen = origen
        self.destino = destino
    
    def mostrar_info(self):
        print(f"ID Seguimiento: {self.id_seguimiento} - Peso: {self.peso_kg} kg - Origen: {self.origen} - Destino: {self.destino}")

    def calcular_costo_base(self):
        return self.peso_kg * 2.5
    
class PaqueteFragil(Paquete):
    def __init__(self, id_seguimiento, peso_kg, origen, destino, seguro=True):
        super().__init__(id_seguimiento, peso_kg, origen, destino)
        self.seguro = seguro

    def calcular_costo_base(self):
        costo = super().calcular_costo_base()
        if self.seguro:
            costo += 10
        return costo

    def mostrar_advertencia(self):
        print(f"⚠️ FRÁGIL - MANEJAR CON CUIDADO")

class PaqueteExpress(Paquete):
    def __init__(self, id_seguimiento, peso_kg, origen, destino, fecha_limite):
        from datetime import datetime, timedelta
        super().__init__(id_seguimiento, peso_kg, origen, destino)
        if isinstance(fecha_limite, str):
            self.fecha_limite = datetime.strptime(fecha_limite, "%d-%m-%Y")
        else:
            self.fecha_limite = fecha_limite
    
    def calcular_costo_base(self):
        return super().calcular_costo_base() * 2
    
    def tiempo_restante(self, fecha_actual):
        from datetime import datetime, timedelta
        if isinstance(fecha_actual, str):
            fecha_actual = datetime.strptime(fecha_actual, "%d-%m-%Y")
        diferencia = self.fecha_limite - fecha_actual
        return diferencia.days
    
p1 = Paquete("PKG01", 4, "China", "Madrid")
p1.mostrar_info()
print(p1.calcular_costo_base(), "€")

p21 = PaqueteFragil("PKG02", 1, "Alemania", "Francia", True)
p21.mostrar_info()
p21.mostrar_advertencia()
print(p21.calcular_costo_base(), "€")

p22 = PaqueteFragil("PKG03", 1, "Francia", "Alemania", False)
p22.mostrar_info()
p22.mostrar_advertencia()
print(p22.calcular_costo_base(), "€")

p3 = PaqueteExpress("PKG04", 3, "España", "Holanda", "20-11-2025")
p3.mostrar_info()
print(p3.calcular_costo_base())
print(p3.tiempo_restante("17-11-2025"), "días restantes")

print("\n--- EJERCICIO 7 ---")
class PlanSuscripcion:
    def __init__(self, nombre_usuario, meses_contratados):
        self.nombre_usuario = nombre_usuario
        self.meses_contratados = meses_contratados
    
    def calcular_precio(self):
        return 0
    
    def mostrar_resumen(self):
        precio_total = self.calcular_precio()
        print(f"👤Usuario: {self.nombre_usuario}\n📅Duración: {self.meses_contratados} meses\n💰Precio total: {precio_total}€")

class PlanBasico(PlanSuscripcion):
    precio_mes = 7.99
    calidad = "720p"
    pantallas = 1
    def __init__(self, nombre_usuario, meses_contratados):
        super().__init__(nombre_usuario, meses_contratados)
    
    def calcular_precio(self):
        return self.precio_mes * self.meses_contratados
    
    def mostrar_resumen(self):
        super().mostrar_resumen()
        print(f"📺Plan básico\n🎬Calidad de video: {self.calidad}\n📱Pantallas simultáneas: {self.pantallas}\n💵Precio mensual: {self.precio_mes}€")
    
    def mostrar_caracteristicas(self):
        print(f"Plan: Básico")
        print(f"  • Usuario: {self.nombre_usuario}")
        print(f"  • Meses: {self.meses_contratados}")
        print(f"  • Precio/mes: {self.precio_mes}€")
        print(f"  • Precio total: {self.calcular_precio():.2f}€")
        print(f"  • Calidad: {self.calidad}")
        print(f"  • Pantallas: {self.pantallas}")

class PlanEstandar(PlanSuscripcion):
    precio_mes = 12.99
    calidad = "1080p"
    pantallas = 2
    descuento_anual = 0.15
    def __init__(self, nombre_usuario, meses_contratados):
        super().__init__(nombre_usuario, meses_contratados)
    
    def calcular_precio(self):
        precio_total = self.precio_mes * self.meses_contratados
        if self.meses_contratados >= 12:
            precio_total -= precio_total * self.descuento_anual
        return round(precio_total, 2)
    
    def mostrar_resumen(self):
        super().mostrar_resumen()
        print(f"📺Plan estándar\n🎬Calidad de video: {self.calidad}\n📱Pantallas simultáneas: {self.pantallas}\n💵Precio mensual: {self.precio_mes}€")
        if self.meses_contratados >= 12:
            print(f"(📉Descuento del 15% aplicado por membresía igual o superior a 12 meses)")
        
    def mostrar_caracteristicas(self):
        print(f"Plan: Estándar")
        print(f"  • Usuario: {self.nombre_usuario}")
        print(f"  • Meses: {self.meses_contratados}")
        print(f"  • Precio/mes: {self.precio_mes}€")
        print(f"  • Precio total: {self.calcular_precio():.2f}€")
        if self.meses_contratados >= 12:
            print(f"(Descuento del 15% aplicado por membresía igual o superior a 12 meses)")
        print(f"  • Calidad: {self.calidad}")
        print(f"  • Pantallas: {self.pantallas}")

class PlanPremium(PlanSuscripcion):
    precio_mes = 17.99
    calidad = "4K"
    pantallas = 4
    descargas = "ilimitadas"
    descuento_anual = 0.2
    def __init__(self, nombre_usuario, meses_contratados):
        super().__init__(nombre_usuario, meses_contratados)
    
    def calcular_precio(self):
        precio_total = self.precio_mes * self.meses_contratados
        if self.meses_contratados >= 12:
            precio_total -= precio_total * self.descuento_anual
        return round(precio_total, 2)
    
    def mostrar_resumen(self):
        super().mostrar_resumen()
        print(f"📺Plan premium\n🎬Calidad de video: {self.calidad}\n📱Pantallas simultáneas: {self.pantallas}\n⬇️ Descargas: {self.descargas}\n💵Precio mensual: {self.precio_mes}€")
        if self.meses_contratados >= 12:
            print(f"(📉Descuento del 20% aplicado por membresía igual o superior a 12 meses)")

    def mostrar_caracteristicas(self):
        print(f"Plan: Premium")
        print(f"  • Usuario: {self.nombre_usuario}")
        print(f"  • Meses: {self.meses_contratados}")
        print(f"  • Precio/mes: {self.precio_mes}€")
        if self.meses_contratados >= 12:
            print(f"(Descuento del 20% aplicado por membresía igual o superior a 12 meses)")
        print(f"  • Precio total: {self.calcular_precio():.2f}€")
        print(f"  • Calidad: {self.calidad}")
        print(f"  • Pantallas: {self.pantallas}")

p1 = PlanBasico("Ethan", 6)
p1.mostrar_resumen()

p21 = PlanEstandar("Borja", 10)
print()
p21.mostrar_resumen()

p22 = PlanEstandar("Sergio", 12)
print()
p22.mostrar_resumen()

p31 = PlanPremium("Alejandro", 7)
print()
p31.mostrar_resumen()

p32 = PlanPremium("Oscar", 15)
print()
p32.mostrar_resumen()

print("\n--- EJERCICIO 8---")
class Recordatorio:
    def __init__(self, titulo, descripcion):
        self.titulo = titulo
        self.descripcion = descripcion
    
    def activar(self):
        print("")

class RecordatorioSimple(Recordatorio):
    def __init__(self, titulo, descripcion):
        super().__init__(titulo, descripcion)

    def activar(self):
        print(f"RECORDATORIO SIMPLE")
        print(f"{self.titulo}: {self.descripcion}")

class RecordatorioEmail(Recordatorio):
    def __init__(self, titulo, descripcion, email_destinatario):
        super().__init__(titulo, descripcion)
        self.email_destinatario = email_destinatario
    
    def activar(self):
        print(f"RECORDATORIO POR EMAIL")
        print(f"Enviar a: {self.email_destinatario}")
        print(f"{self.titulo}: {self.descripcion}")

class RecordatorioSonoro(Recordatorio):
    tonos_validos = ["suave", "normal", "urgente"]
    def __init__(self, titulo, descripcion, tono):
        super().__init__(titulo, descripcion)
        if tono not in self.tonos_validos:
            raise ValueError(f"Tono {tono} no válido, debe ser: {self.tonos_validos}")
        self.tono = tono
    
    def activar(self):
        if self.tono == "suave":
            icono = "🟢"
            sonido = "(Ding)"
        elif self.tono == "normal":
            icono = "🟡"
            sonido = "(Ring, ring)"
        else:
            icono = "🔴"
            sonido = "(ALERTA, ALERTA)"
        print(f"RECORDATORIO SONORO {sonido}")
        print(f"{icono} {self.titulo}: {self.descripcion}")

class RecordatorioRecurrente(Recordatorio):
    frecuencias_validas = ["diaria", "semanal", "mensual"]
    def __init__(self, titulo, descripcion, frecuencia):
        super().__init__(titulo, descripcion)
        if frecuencia not in self.frecuencias_validas:
            raise ValueError(f"Frecuencia {frecuencia} no válida, debe ser: {self.frecuencias_validas}")
        self.frecuencia = frecuencia
    
    def activar(self):
        print(f"RECORDATORIO CON FRECUENCIA")
        print(f"{self.titulo}: {self.descripcion}")
        if self.frecuencia == "diaria":
            print(f"(Este recordatorio se repetirá mañana)")
        elif self.frecuencia == "semanal":
            print(f"(Este recordatorio se repetirá dentro de 1 semana)")
        else:
            print(f"(Este recordatorio se repetirá dentro de 1 mes)")

recordatorios = [
    RecordatorioSimple("Comprar leche", "No olvidar"),
    RecordatorioEmail("Reunión proyecto", "A las 15:00", "jefe@empresa.com"),
    RecordatorioSonoro("Tomar medicina", "Importante", "urgente"),
    RecordatorioRecurrente("Ejercicio", "30 minutos", "diaria")
]

def procesar_recordatorios(lista_recordatorios):
    for index, recordatorio in enumerate(lista_recordatorios, 1):
        print(f"Recordatorio {index}/{len(lista_recordatorios)}:")
        recordatorio.activar()
        print()

procesar_recordatorios(recordatorios)

print("\n--- EJERCICIO 9---")
class Reserva:
    precio_base_noche = 50
    def __init__(self, nombre_cliente, num_noches, tipo_habitacion):
        self.nombre_cliente = nombre_cliente
        self.num_noches = num_noches
        self.tipo_habitacion = tipo_habitacion
    
    def calcular_total(self):
        return round(self.num_noches * Reserva.precio_base_noche, 2)

    def confirmar_reserva(self):
        print(f"✅ RESERVA CONFIRMADA: {self.nombre_cliente}, {self.num_noches} noches, habitación {self.tipo_habitacion} - {self.calcular_total()}€")

class ReservaConDesayuno(Reserva):
    precio_desayuno = 12
    def __init__(self, nombre_cliente, num_noches, tipo_habitacion):
        super().__init__(nombre_cliente, num_noches, tipo_habitacion)
    
    def calcular_total(self):
        return round(super().calcular_total() + (self.precio_desayuno * self.num_noches), 2)
    
    def confirmar_reserva(self):
        super().confirmar_reserva()
        print(f"➕ Incluye:")
        print(f"•   Desayuno")

class ReservaSuite(ReservaConDesayuno):
    def __init__(self, nombre_cliente, num_noches, tipo_habitacion):
        super().__init__(nombre_cliente, num_noches, tipo_habitacion)
    
    def calcular_total(self):
        precio_base_original = self.num_noches * self.precio_base_noche
        total_con_desayuno = super().calcular_total()
        precio_base_suite = precio_base_original * 3
        ajuste_suite = precio_base_suite - precio_base_original
        costo_premium = self.num_noches * 30
        return total_con_desayuno + ajuste_suite + costo_premium
    
    def confirmar_reserva(self):
        super().confirmar_reserva()
        print(f"•   Servicios premium (spa, minibar, room service)")

class ReservaGrupo(Reserva):
    def __init__(self, nombre_cliente, num_noches, tipo_habitacion, num_habitaciones):
        super().__init__(nombre_cliente, num_noches, tipo_habitacion)
        self.num_habitaciones = num_habitaciones
    
    def calcular_total(self):
        total_sin_descuento = super().calcular_total() * self.num_habitaciones
        if self.num_habitaciones > 5:
            descuento = total_sin_descuento * 0.15
            return round(total_sin_descuento - descuento, 2)
        return round(total_sin_descuento, 2)

    def confirmar_reserva(self):
        super().confirmar_reserva()
        print(f"Número de habitaciones: {self.num_habitaciones}")
        if self.num_habitaciones > 5:
            print(f"•   descuento del 15% aplicado (>5 habitaciones)")

reservas = [
    Reserva("Ethan", 2, "estándar"),
    ReservaConDesayuno("Borja", 4, "doble"),
    ReservaSuite("Oscar", 5, "Suite Premium"),
    ReservaGrupo("Alejandro", 7, "estándar", 6)
]

def procesar_reservas(lista_reservas):
    for reserva in lista_reservas:
        reserva.confirmar_reserva()
        print()

procesar_reservas(reservas)

print("\n--- EJERCICIO 10 ---")
class Persona:
    def __init__(self, nombre, edad, dni):
        self.nombre = nombre
        self.edad = edad
        self.dni = dni
    
    def presentarse(self):
        print(f"Nombre: {self.nombre}\nEdad: {self.edad} años\nDNI: {self.dni}\n")

class Enseñante:
    def __init__(self, asignatura):
        self.asignatura = asignatura
        self.contador_clases = 0
    
    def impartir_clase(self):
        self.contador_clases += 1
        print(f"Impartiendo clase de {self.asignatura}")
    
class Investigador:
    def __init__(self, area_investigacion):
        self.area_investigacion = area_investigacion
        self.papers_publicados = []
    
    def publicar_paper(self, titulo):
        from datetime import datetime, timedelta
        paper = {
            "titulo": titulo,
            "fecha": datetime.now().strftime("%d-%m-%Y"),
            "area": self.area_investigacion
        }
        self.papers_publicados.append(paper)
        print(f"\n{titulo} publicado")

class ProfesorInvestigador(Persona, Enseñante, Investigador):
    def __init__(self, nombre, edad, dni, asignatura, area_investigacion):
        Persona.__init__(self, nombre, edad, dni)
        Enseñante.__init__(self, asignatura)
        Investigador.__init__(self, area_investigacion)
    
    def presentarse(self):
        print(f"PROFESOR INVESTIGADOR")
        super().presentarse()
        print(f"Asignatura: {self.asignatura}")
        print(f"Área de investigación: {self.area_investigacion}\n")

    def obtener_balance_actividades(self):
        print(f"\nBalance de actividades:")
        print(f"Clases impartidas: {self.contador_clases}")
        print(f"Papers publicados: {len(self.papers_publicados)}")

class DocenteTutor(Persona, Enseñante):
    def __init__(self, nombre, edad, dni, asignatura):
        Persona.__init__(self, nombre, edad, dni)
        Enseñante.__init__(self, asignatura)
        self.alumnos_tutorizados = []
    
    def asignar_tutor(self, nombre_alumno):
        self.alumnos_tutorizados.append(nombre_alumno)
        return self.alumnos_tutorizados

    def listar_tutorados(self):
        print("Alumnos tutorizados:")
        for alumno in self.alumnos_tutorizados:
            print(f"    - {alumno}")

p1 = ProfesorInvestigador(
    nombre="Dr. Ethan Macias",
    edad=31,
    dni="12345678A",
    asignatura="Inteligencia Artificial",
    area_investigacion="Machine Learning"
)
p1.presentarse()
p1.impartir_clase()
p1.impartir_clase()
p1.publicar_paper("Aplicaciones de IA en Medicina")
p1.obtener_balance_actividades()

print("\n--- EJERCICIO 11 ---")
import json
class ExportadorCSV:
    def __init__(self, delimitador=","):
        self.delimitador = delimitador
    
    def exportar(self, datos, nombre_archivo):
        print(f"{self.delimitador.join(datos.keys())}")
        max_len = max(len(v) if isinstance(v, list) else 1 for v in datos.values())
        for i in range(max_len):
            fila = [str(datos[k][i]) if isinstance(datos[k], list) and i < len(datos[k]) else "" for k in datos.keys()]
            print(f"{self.delimitador.join(fila)}")
        print(f"✅ {nombre_archivo}.csv exportado\n")

class ExportadorJSON:
    def __init__(self, formato_bonito=True):
        self.formato_bonito = formato_bonito
    
    def exportar(self, datos, nombre_archivo):
        contenido = json.dumps(datos, indent=2 if self.formato_bonito else None)
        print(f"    {contenido}")
        print(f"✅ {nombre_archivo}.json exportado\n")

class ExportadorExcel:
    def __init__(self, nombre_hoja="Hoja1"):
        self.nombre_hoja = nombre_hoja
    
    def exportar(self, datos, nombre_archivo):
        print(f"Hoja: {self.nombre_hoja}")
        if isinstance(datos, dict):
            for k,v in datos.items():
                print(f"    {k}: {v}")
        print(f"✅ {nombre_archivo}.xlsx exportado\n")

class ExportadorPDF:
    def __init__(self, orientacion="vertical"):
        self.orientacion = orientacion
    
    def exportar(self, datos, nombre_archivo):
        print(f"Orientación: {self.orientacion}")
        print(f"Datos: {datos}")
        print(f"✅ {nombre_archivo}.pdf exportado\n")

datos_prueba = {
    "estudiantes": ["Ana", "Carlos", "Maria"],
    "notas": [8.5, 9.0, 7.5]
}

def procesar_exportacion(exportador, datos, archivo):
    exportador.exportar(datos, archivo)

exportadores = [
    ExportadorCSV(delimitador=";"),
    ExportadorJSON(formato_bonito=True),
    ExportadorExcel(nombre_hoja="Datos"),
    ExportadorPDF(orientacion="vertical")
]

for exp in exportadores:
    procesar_exportacion(exp, datos_prueba, "datos")

print("\n--- EJERCICIO 12 ---")
class ProductoElectronico:
    def __init__(self, marca, modelo, garantia_meses):
        self.marca = marca
        self.modelo = modelo
        self.garantia_meses = garantia_meses
    
    def info_garantia(self):
        print(f"{self.marca} {self.modelo} - Garantía de {self.garantia_meses} meses")
    
class DispositivoAlmacenamiento:
    def __init__(self, capacidad_gb):
        self.capacidad_gb = capacidad_gb
    
    def mostrar_capacidad(self):
        print(f"{self.capacidad_gb} GB")

class DispositivoConectividad:
    def __init__(self, tipo_conexion):
        self.tipo_conexion = tipo_conexion
    
    def listar_conexiones(self):
        print(f"Conexiones disponibles:")
        for con in self.tipo_conexion:
            print(f"    -{con}")

class TabletModerna(ProductoElectronico, DispositivoAlmacenamiento, DispositivoConectividad):
    def __init__(self, marca, modelo, garantia_meses, capacidad_gb, tipo_conexion, tamano_pantalla_pulgadas):
        ProductoElectronico.__init__(self, marca, modelo, garantia_meses)
        DispositivoAlmacenamiento.__init__(self, capacidad_gb)
        DispositivoConectividad.__init__(self, tipo_conexion)
        self.tamano_pantalla_pulgadas = tamano_pantalla_pulgadas
    
    def especificaciones_completas(self):
        super().info_garantia()
        print(f"Características:")
        super().mostrar_capacidad()
        super().listar_conexiones()
        print()
    
class RelojInteligente(ProductoElectronico, DispositivoConectividad):
    def __init__(self, marca, modelo, garantia_meses, tipo_conexion, autonomia_dias, resistencia_agua=True):
        ProductoElectronico.__init__(self, marca, modelo, garantia_meses)
        DispositivoConectividad.__init__(self, tipo_conexion)
        self.resistencia_agua = resistencia_agua
        self.autonomia_dias = autonomia_dias
    
    def info_autonomia(self):
        super().info_garantia()
        print(f"Información de la batería:")
        print(f"Autonomía (días): {self.autonomia_dias}")
    
tablet = TabletModerna(
    marca="Samsung",
    modelo="Galaxy Tab S9",
    garantia_meses=24,
    capacidad_gb=256,
    tipo_conexion=["WiFi 6", "5G", "Bluetooth 5.3"],
    tamano_pantalla_pulgadas=11.0)
tablet.especificaciones_completas()

reloj = RelojInteligente(
    marca="Apple",
    modelo="Watch Ultra 2",
    garantia_meses=12,
    tipo_conexion=["WiFi 6", "5G", "Bluetooth 5.3"],
    autonomia_dias=1.5,
    resistencia_agua=True
)
reloj.info_autonomia()

print("\n--- EJERCICIO 13 ---")
class ItemMenu:
    def __init__(self, nombre, precio, disponible=True):
        self.nombre = nombre
        self.precio = precio
        self.disponible = disponible
    
    def mostrar(self):
        if self.disponible:
            print(f"{self.nombre} - {self.precio}€ - 🟢 DISPONIBLE")
        else:
            print(f"{self.nombre} - {self.precio}€ - 🔴 NO DISPONIBLE")
    
    def calcular_precio_final(self):
        return self.precio

class Entrante(ItemMenu):
    def __init__(self, nombre, precio, disponible, es_vegetariano=False):
        super().__init__(self, nombre, precio, disponible)
        self.es_vegetariano = es_vegetariano
    
    def calcular_precio_final(self):
        precio_base = super().calcular_precio_final()
        if self.es_vegetariano:
            return precio_base - (precio_base * 0.1)
        return precio_base

    def mostrar(self):
        super().mostrar()
        if self.es_vegetariano:
            print(f"🥗 Es vegetariano (10% descuento)")
        print(f"Precio final: {self.calcular_precio_final():.2f}€")

class PlatoPrincipal(ItemMenu):
    def __init__(self, nombre, precio, disponible, tipo, tamano_porcion):
        super().__init__(self, nombre, precio, disponible)
        self.tipo = tipo
        self.tamano_porcion = tamano_porcion
    
    def calcular_precio_final(self):
        precio_base = super().calcular_precio_final()
        if self.tamano_porcion == "pequeña":
            return precio_base - 2
        elif self.tamano_porcion == "mediana":
            return precio_base
        return precio_base + 3
    
    def mostrar(self):
        super().mostrar()
        print(f"Tipo: {self.tipo} | Porción: {self.tamano_porcion}")
        print(f"Precio final: {self.calcular_precio_final():.2f}€")

class Postre(ItemMenu):
    def __init__(self, nombre, precio, disponible, calorias, tiene_azucar=True):
        super().__init__(self, nombre, precio, disponible)
        self.calorias = calorias
        self.tiene_azucar = tiene_azucar
    
    def calcular_precio_final(self):
        if self.tiene_azucar == False:
            return super().calcular_precio_final() + 1.5
        return super().calcular_precio_final()
    
    def mostrar(self):
        super().mostrar()
        if self.tiene_azucar == True:
            print(f"{self.calorias} kcal (tiene azúcar)")
        else:
            print(f"{self.calorias} kcal (no tiene azúcar)")
        print(f"Precio final: {self.calcular_precio_final():.2f}€")
    
class Bebida(ItemMenu):
    def __init__(self, nombre, precio, disponible, tamano_ml, es_alcoholica=False):
        super().__init__(self, nombre, precio, disponible)
        self.tamano_ml = tamano_ml
        self.es_alcoholica = es_alcoholica
    
    def calcular_precio_final(self):
        if self.es_alcoholica:
            return super().calcular_precio_final() + 2
        return super().calcular_precio_final()
    
    def mostrar(self):
        super().mostrar()
        if self.es_alcoholica == True:
            print(f"{self.tamano_ml} ml (alcohólica)")
        else:
            print(f"{self.tamano_ml} ml (sin alcohol)")
        print(f"Precio final: {self.calcular_precio_final():.2f}")

class Empleado:
    total_empleados = 0
    salario_base = 1200
    def __init__(self, nombre, id_empleado, turno):
        self.nombre = nombre
        self.id_empleado = id_empleado
        self.turno = turno
        total_empleados += 1
    
    def fichar_entrada(self):
        print(f"Entrada fichada")
    
    def fichar_salida(self):
        print(f"Salida fichada")
    
    @classmethod
    def obtener_total_empleados(cls):
        return cls.total_empleados
    
    @staticmethod
    def validar_turno(turno):
        if turno in ["mañana", "tarde", "noche"]:
            print(f"Turno de: {turno}")
        else:
            print(f"Turno no válido, debe ser: mañana, tarde o noche")

class Cocinero(Empleado):
    def __init__(self, nombre, id_empleado, turno, especialidad):
        super().__init__(self, nombre, id_empleado, turno)
        self.especialidad = especialidad
    
    def preparar_plato(self, plato):
        print(f"{self.id_empleado} ({self.nombre}) preparando {plato}")
    
class Camarero(Empleado):
    def __init__(self, nombre, id_empleado, turno, numero_mesas_asignadas):
        super().__init__(nombre, id_empleado, turno)
        self.numero_mesas_asignadas = numero_mesas_asignadas
    
    def tomar_pedido(self, pedido):
        print(f"{self.id_empleado} ({self.nombre}) tomando pedido #{pedido}")
    
    def servir_mesa(self, mesa):
        print(f"{self.id_empleado} ({self.nombre}) sirviendo a mesa #{mesa}")
    
class Supervisor(Empleado):
    def __init__(self, nombre, id_empleado, turno):
        super().__init__(nombre, id_empleado, turno)
    
    def supervisar_turno(self):
        print(f"{self.id_empleado} ({self.nombre}) supervisando turno de {self.turno}")
    
    def generar_reporte(self):
        print(f"{self.id_empleado} ({self.nombre}) generando reporte del turno de {self.turno}")

class ChefExecutive(Cocinero, Supervisor):
    def __init__(self, nombre, id_empleado, turno, especialidad, anos_experiencia):
        Cocinero.__init__(self, nombre, id_empleado, turno, especialidad)
        self.anos_experiencia = anos_experiencia
    
    def calcular_salario(self):
        return self.salario_base + (self.anos_experiencia * 100)
    
class Pedido:
    def __init__(self, num_mesa):
        self.num_mesa = num_mesa
        self.items = []
        self.estado = "pendiente"
        self.descuento_aplicado = 0
    
    def agregar_item(self, item):
        if not item.disponible:
            print(f"❌ {item.nombre} no disponible")
            return False
        self.items.append(item)
        print(f"✅ {item.nombre} añadido al pedido de mesa {self.num_mesa}")
        return True
    
    def eliminar_item(self, item):
        if item in self.items:
            self.items.remove(item)
            print(f"🗑️ {item} eliminado de la lista")
            return True
        else:
            print(f"⚠️ {item} no se encuentra en la lista")
            return False
        
    def calcular_total(self, item):
        subtotal = sum(item.calcular_precio_final() for item in self.items)
        total = subtotal * (1 - self.descuento_aplicado)
        return total
    
    def aplicar_descuento(self, porcentaje):
        subtotal = sum(item.calcular_precio_final() for item in self.items)
        if subtotal > 50:
            self.descuento_aplicado = porcentaje / 100
            print(f"📉 Descuento del {porcentaje}% aplicado")
        else:
            print(f"⚠️ El total debe ser superior a 50€ para aplicar descuento")
    
    def cambiar_estado(self, nuevo_estado):
        estados_validos = ["pendiente", "preparando", "listo", "servido"]
        if nuevo_estado in estados_validos:
            self.estado = nuevo_estado
            print(f"Pedido mesa {self.num_mesa}: {self.estado}")
            return True
        else:
            print(f"❌ Estado '{nuevo_estado}' no válido")
            return False