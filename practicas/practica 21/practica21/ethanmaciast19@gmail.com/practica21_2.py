# Databricks notebook source
# MAGIC %md
# MAGIC ## Ejercicio 1:
# MAGIC
# MAGIC <aside>
# MAGIC
# MAGIC Has sido contratado para una compañía global de viajes. Tu primera tarea es ayudar a la empresa a mejorar sus operaciones analizando los datos de vuelos. 
# MAGIC
# MAGIC Tienes **dos dataset** en tu espacio de trabajo:
# MAGIC
# MAGIC - Uno que contiene detalles sobre los vuelos ([`flights`](https://tajamar365.sharepoint.com/:x:/s/3431-MasterIA2025-2026/EVx8S-FhnDZLiCvqv0NXb2kBd7JLXcybP4_pyrknGIbhRg?e=PreVUB)).
# MAGIC - Otro que tiene información sobre los aeropuertos de destino ([`airports`](https://tajamar365.sharepoint.com/:x:/s/3431-MasterIA2025-2026/EUS5AAmLuSBAi6hOEpHYjX0BqZs3g9kYPNXu9J3cpBR5bw?e=OUA33L)).
# MAGIC
# MAGIC Combina estos conjuntos de datos para crear un dataset que relacione cada vuelo con su **aeropuerto de destino**.
# MAGIC
# MAGIC ### ✅ **Instrucciones**
# MAGIC
# MAGIC - Examina el DataFrame `airports`. Observa qué columna clave te permitirá unir `airports` con la tabla `flights`.
# MAGIC - Une el DataFrame `flights` con `airports` usando la columna `"dest"`.
# MAGIC     
# MAGIC     Guarda el resultado como `flights_with_airports`.
# MAGIC     
# MAGIC - Examina de nuevo `flights_with_airports`. Observa la nueva información que se ha añadido. Muestra el resultado
# MAGIC </aside>

# COMMAND ----------

from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("Practica21").getOrCreate()
df1 = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/airports(in).csv", header=True, inferSchema=True)
df2 = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/flights(in).csv", header=True, inferSchema=True)

# COMMAND ----------

flights_with_airports = df2.join(
    df1,
    df2["dest"] == df1["airport_code"],
    how="left"
)
flights_with_airports.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Ejercicio 2:
# MAGIC
# MAGIC <aside>
# MAGIC
# MAGIC Has sido contratado para una compañía. Tienes dos archivos CSV:
# MAGIC
# MAGIC - Uno con información de empleados del **Departamento A: [dept_a.csv](https://tajamar365.sharepoint.com/:x:/s/3431-MasterIA2025-2026/ETLSCKiVZVROnI8EfEOJn4AB6sKcoYLha2ZnfxXIuouG4w?e=mvoZPd)**
# MAGIC - Otro con empleados del **Departamento B: [dept_b.csv](https://tajamar365.sharepoint.com/:x:/s/3431-MasterIA2025-2026/EVuezLyY7A1Jpyb0WdyUyGEBaXTdclXirMT3wIxgVNFDtg?e=IJVjWh)**
# MAGIC
# MAGIC Tu tarea es combinarlos en un solo DataFrame para analizar todos los empleados juntos.
# MAGIC
# MAGIC ### 🎯 **Instrucciones**
# MAGIC
# MAGIC 1️⃣ Carga ambos archivos como DataFrames en PySpark.
# MAGIC
# MAGIC 2️⃣ Verifica que ambos DataFrames tengan **el mismo esquema**.
# MAGIC
# MAGIC 3️⃣ Aplica `.union()` para unir las filas de ambos DataFrames en uno solo llamado `all_employees`.
# MAGIC
# MAGIC 4️⃣ Muestra el resultado final.
# MAGIC
# MAGIC </aside>

# COMMAND ----------

dept_a = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/dept_a(in).csv", header=True, inferSchema=True)
dept_b = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/dept_b(in).csv", header=True, inferSchema=True)

# COMMAND ----------

all_employees = dept_a.union(dept_b)
all_employees.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Ejercicio 3:
# MAGIC
# MAGIC Combina varias columnas de calificaciones en un solo array usando PySpark y practica operaciones sobre ese array.
# MAGIC
# MAGIC ### ✅ Instrucciones
# MAGIC
# MAGIC 1️⃣ Carga el archivo [`students.csv`](https://tajamar365.sharepoint.com/:x:/s/3431-MasterIA2025-2026/EQJfhcRXl7pJt1Jhhdun_gIB4w5BmQgFmzxpiHFlQ6fAfQ?e=ghBifI) como DataFrame.
# MAGIC
# MAGIC 2️⃣ Usa la función `array()` para combinar las columnas `score1`, `score2` y `score3` en una nueva columna llamada `scores_array`.
# MAGIC
# MAGIC 3️⃣ Muestra el DataFrame resultante para ver la nueva columna `scores_array`.
# MAGIC
# MAGIC 4️⃣ Calcula la longitud del array de calificaciones para cada estudiante usando `size()`.
# MAGIC

# COMMAND ----------

from pyspark.sql.functions import array, size
students = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/students(in).csv", header=True, inferSchema=True)

scores_array = students.withColumn(
    "scores_array",
    array("score1", "score2", "score3")
)
scores_array.show()

# COMMAND ----------

students_with_size = scores_array.withColumn(
    "num_scores",
    size("scores_array")
)
students_with_size.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Ejercicio 4:
# MAGIC
# MAGIC <aside>
# MAGIC
# MAGIC Combina varias columnas de atributos de producto en un solo `map` de clave-valor usando PySpark y explora cómo acceder a sus pares.
# MAGIC
# MAGIC ### ✅ Instrucciones
# MAGIC
# MAGIC 1️⃣ Carga el archivo [`products.csv`](https://tajamar365.sharepoint.com/:x:/s/3431-MasterIA2025-2026/ESOQE5FM2-5IiArG9ds-LL4Bd3v-2jPzmCOMWEIl0afKSA?e=ccxYUZ) como DataFrame.
# MAGIC
# MAGIC 2️⃣ Usa la función `create_map()` para combinar las columnas `brand`, `warranty_years` y `color` en una nueva columna llamada `properties_map`.
# MAGIC
# MAGIC 3️⃣ Muestra el DataFrame resultante para ver la nueva columna `properties_map`.
# MAGIC
# MAGIC 4️⃣ Accede a un valor específico del map (por ejemplo, la clave `"brand"`).
# MAGIC
# MAGIC </aside>

# COMMAND ----------

from pyspark.sql.functions import create_map, lit, col, expr
products = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/products(in).csv", header=True, inferSchema=True)

products = products.withColumn(
  "warranty_years",
  expr("try_cast(warranty_years AS integer)")
)
propierties_map = products.withColumn(
  "propierties_map",
  create_map(
    lit("brand"), col("brand"),
    lit("warranty_years"), col("warranty_years"),
    lit("color"), col("color")
  )
)
propierties_map.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Ejercicio 5:
# MAGIC
# MAGIC <aside>
# MAGIC Combina varias columnas de dirección en un solo `Struct` usando PySpark y aprende a acceder a los campos internos de ese `Struct`.
# MAGIC
# MAGIC ### ✅ Instrucciones
# MAGIC
# MAGIC 1️⃣ Carga el archivo [`employees.csv`](https://tajamar365.sharepoint.com/:x:/s/3431-MasterIA2025-2026/EWzWpIP15h1MoptISglX48MBUIxRnJoDuguVAtc8huYh5Q?e=GTUX1p) como DataFrame.
# MAGIC
# MAGIC 2️⃣ Usa la función `struct()` para combinar las columnas `street`, `city` y `zip_code` en una nueva columna llamada `address_struct`.
# MAGIC
# MAGIC 3️⃣ Muestra el DataFrame resultante para ver la nueva columna `address_struct`.
# MAGIC
# MAGIC 4️⃣ Accede a un campo interno del `Struct` (por ejemplo, `city`).
# MAGIC
# MAGIC </aside>

# COMMAND ----------

from pyspark.sql.functions import struct
employees = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/employees.csv", header=True, inferSchema=True)

address_struct = employees.withColumn(
  "address_struct",
  struct("street", "city", "zip_code")
)

address_struct.show()

# COMMAND ----------

city = address_struct.select(
    col("name"),
    col("address_struct.city").alias("city_from_struct")
)
city.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Ejercicio 6
# MAGIC Combinar una lista de estudiantes con su información de becas usando un `LEFT JOIN`. Esto permite conservar **todos los estudiantes**, incluso los que **no tienen beca**.
# MAGIC
# MAGIC ### ✅ Instrucciones
# MAGIC
# MAGIC 1️⃣ Carga ambos archivos como DataFrames en PySpark.
# MAGIC
# MAGIC 2️⃣ Realiza un `LEFT JOIN` de  [`students_leftjoin.csv`](https://tajamar365.sharepoint.com/:x:/s/3431-MasterIA2025-2026/EYZx60jLPbdFvy6485bCXWsBB_781TjmZA4oZoiVeWAtkA?e=bdBlru) con [`scholarships_leftjoin.csv`](https://tajamar365.sharepoint.com/:x:/s/3431-MasterIA2025-2026/ERLdYI3hexhMjK4jmp3gA_sBPNdLoBIL147UQ1y6o7uQ4Q?e=yyij4N) usando la columna `student_id`.
# MAGIC
# MAGIC 3️⃣ Guarda el resultado como `students_with_scholarships`.
# MAGIC
# MAGIC 4️⃣ Muestra el resultado y verifica que **los estudiantes sin beca aparecen con valores `null` en `scholarship_type`**.

# COMMAND ----------

students_lj = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/students_leftjoin(in).csv", header=True, inferSchema=True)
scholarships_lj = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/scholarships_leftjoin(in).csv", header=True, inferSchema=True)

students_with_scolarships = students_lj.join(
  scholarships_lj,
  how="left"
)
students_with_scolarships.show(truncate=False)

# COMMAND ----------

