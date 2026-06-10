# Databricks notebook source
# MAGIC %md
# MAGIC ## Ejercicio 1.
# MAGIC
# MAGIC - Crea un DataFrame de PySpark a partir de un archivo csv cualquiera usando el método `spark.read.csv()`.
# MAGIC - Muestra el DataFrame resultante.

# COMMAND ----------

from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("Practica21").getOrCreate()
df = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/customers-1000.csv", header=True, inferSchema=True)
df.show()


# COMMAND ----------

# MAGIC %md
# MAGIC ## Ejercicio 2
# MAGIC
# MAGIC Tienes un archivo de [salarios de Data Scientists](https://tajamar365.sharepoint.com/:x:/s/3431-MasterIA2025-2026/EQWRZaWYAa9MlNpl6lCW1J4BVTwkkIBxvGnv3TlsmKQQlw?e=pYDhfH) de empresas de distintos tamaños, desde pequeñas hasta grandes. Quieres ver si existe una diferencia importante entre los salarios promedio agrupados por tamaño de la empresa.
# MAGIC
# MAGIC ### ✅ Instrucciones
# MAGIC
# MAGIC - Carga un archivo CSV como un DataFrame e infiere el esquema.
# MAGIC - Devuelve el conteo del número de filas.
# MAGIC - Agrupa por la columna `company_size` y calcula el salario promedio con `salary_in_usd`.

# COMMAND ----------

df = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/data_science_salaries(in).csv", header=True, inferSchema=True)
df.show()

# COMMAND ----------

df.count()

# COMMAND ----------

from pyspark.sql.functions import avg
salario_promedio_por_tamano = df.groupby("company_size").agg(avg("salary_in_usd").alias("salario_promedio_usd"))
salario_promedio_por_tamano.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Ejercicio 3.
# MAGIC
# MAGIC Usando el mismo conjunto de datos del ejercicio anterior, te diste cuenta de que solo te interesa conocer los trabajos que son de nivel inicial (`"Entry-level"`) en Canadá. ¿Cómo se ven los salarios allí?
# MAGIC
# MAGIC ### ✅ Instrucciones
# MAGIC
# MAGIC - Filtra para crear un subconjunto del DataFrame donde `company_location` sea `"CANADA"`.
# MAGIC - Calcula el promedio de la columna `salary_in_usd`.
# MAGIC - ¡Muestra el resultado!

# COMMAND ----------

df_canada_entry = df.filter(
    (df["experience_level"] == "Entry-level") &
    (df["company_location"] == "Canada")
)

salario_promedio = df_canada_entry.agg(avg("salary_in_usd").alias("salario_promedio_usd"))
salario_promedio.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Ejercicio 4.
# MAGIC Buscar tres ficheros: Uno en csv, otro en .json y otro en .parquet que hagan todos referencia al mismo esquema. Con PySpark, crear el dataframe para cada archivo, luego unir los tres dataframes en un único dataframe final. Finalmente exportar tu dataframe final a un archivo .csv. 

# COMMAND ----------

df_csv = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/data_science_salaries(in).csv", header=True, inferSchema=True)
df_json = spark.read.option("inferSchema", "true").json("/Workspace/Users/ethanmaciast19@gmail.com/data_science_salaries.json", multiLine=True)
df_parquet = spark.read.parquet("/Workspace/Users/ethanmaciast19@gmail.com/data_science_salaries.parquet")

df_csv.printSchema()
df_json.printSchema()
df_parquet.printSchema()

df_final = df_csv.union(df_json).union(df_parquet)
df_final.coalesce(1).write.mode("overwrite").option("header", "true").csv("/Workspace/Users/ethanmaciast19@gmail.com/data_science_salaries_final")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Ejercicio 5.
# MAGIC
# MAGIC Imagina que tienes un conjunto de datos de un censo que sabes que tiene un encabezado y un esquema. Vamos a cargar ese conjunto de datos y dejar que PySpark infiera el esquema. ¿Qué ves si filtras adultos mayores de 40 años?
# MAGIC
# MAGIC ### ✅ Instrucciones
# MAGIC
# MAGIC - Carga un archivo JSON [`censo.json`](https://tajamar365.sharepoint.com/:u:/s/3431-MasterIA2025-2026/ETnbPGfPIcZErNrTZndheXwB4jiPZ8MWu8tmXR3vcUk14w?e=fdlwTR).
# MAGIC - Filtra los datos para incluir personas con `age` mayor que `40`.
# MAGIC - Muestra los resultados.

# COMMAND ----------

df_censo = spark.read.option("inferSchema", "true").json("/Workspace/Users/ethanmaciast19@gmail.com/censo.json", multiLine=True)

df_mayores_40 = df_censo.filter(df_censo["age"] > 40).show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Ejercicio 6
# MAGIC
# MAGIC Vas a definir un esquema directamente. Para ello usaras el siguiente  diccionario de datos:
# MAGIC
# MAGIC | Variable | Descripción |
# MAGIC | --- | --- |
# MAGIC | **age** | Edad individual |
# MAGIC | **education_num** | Educación por grado |
# MAGIC | **marital_status** | Estado civil |
# MAGIC | **occupation** | Ocupación |
# MAGIC | **income** | Ingreso categórico |
# MAGIC
# MAGIC ### ✅ Instrucciones
# MAGIC
# MAGIC - Especifica el esquema de datos, asignando nombres a las columnas (`age`, `education_num`, `marital_status`, `occupation`, e `income`) y los tipos de columna, estableciendo una coma para el argumento `sep=`.
# MAGIC - Lee los datos de un archivo delimitado por comas llamado [`adult.csv`](https://tajamar365.sharepoint.com/:x:/s/3431-MasterIA2025-2026/EQyzlwSP9T1Co5MHnRxuoL0BOB_j6UtR7TXeEGWgGByw6A?e=SSQyF5).
# MAGIC - Imprime el esquema del DataFrame resultante.

# COMMAND ----------

from pyspark.sql.types import StructType, StructField, IntegerType, StringType
schema = StructType([
    StructField("age", IntegerType(), True),
    StructField("education_num", StringType(), True),
    StructField("marital_status", StringType(), True),
    StructField("occupation", StringType(), True),
    StructField("income", StringType(), True)
])

df = spark.read.option("header", "false").option("sep", ",").schema(schema).csv("/Workspace/Users/ethanmaciast19@gmail.com/adult(in).csv")
df.printSchema()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Ejercicio 7
# MAGIC
# MAGIC Tienes un fichero que se llama [income.csv](https://tajamar365.sharepoint.com/:x:/s/3431-MasterIA2025-2026/EVzMBgXw6tNDnj8mUrmqriMBq1zyB1eqGgpR44os9EbFhQ?e=e6Cgvu) que tiene valores faltantes y valores nulos. Hay que limpiarlo. Elimina las filas que tengan algún valor nulo o faltante y muestra los resultados.
# MAGIC
# MAGIC ### ✅ Instrucciones
# MAGIC
# MAGIC - Con .show() imprime todos los registros del dataset (tiene 40)
# MAGIC - Elimina cualquier fila con valores nulos y los datos faltantes cámbialos por 1 en el DataFrame income.csv.
# MAGIC - Elimina todos los registros que tengan valor = 1
# MAGIC - Muestra el dataframe resultante
# MAGIC - Cambia el nombre de la columna `income` por `salario`
# MAGIC - Crear una nueva columna con nombre `weekly_salary` dividiendo la columna salario entre 52.
# MAGIC - Muestra el dataframe resultante.

# COMMAND ----------

df = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/income(in).csv", header=True, inferSchema=True)
df.show(df.count())

# COMMAND ----------

df_filled = df.fillna(1)
df_filled.show(df_filled.count())

# COMMAND ----------

from pyspark.sql.functions import col, when
df_no_ones = df_filled.filter(col("income") != 1)
df_no_ones.show(df_no_ones.count())

# COMMAND ----------

df_renamed = df_no_ones.withColumnRenamed("income", "salario")
df_renamed.show(df_renamed.count())

# COMMAND ----------

df_final = df_renamed.withColumn("weekly_salary", col("salario") / 52)
df_final.show(df_final.count())

# COMMAND ----------

# MAGIC %md
# MAGIC ## Ejercicio 8.
# MAGIC
# MAGIC Aplicar todos los comandos vistos en esta clase (salvo lo relativo a crear esquemas manualmente) utilizando el fichero [movies.csv](https://tajamar365.sharepoint.com/:x:/s/3431-MasterIA2025-2026/EbRU97wkrWtEu130NiKyR1kB6h-PBEaOxJ8arhBpC68yzg?e=kiLGsA)

# COMMAND ----------

df = spark.read.csv("/Workspace/Users/ethanmaciast19@gmail.com/movies(in).csv", header=True, inferSchema=True)
df.show()

# COMMAND ----------

  total_filas = df.count()
total_filas

# COMMAND ----------

df.select("MOVIES", "YEAR", "GENRE", "RATING", "VOTES").show()

# COMMAND ----------

df_high_rating = df.filter(df["RATING"] > 8.0)
df_high_rating.select("MOVIES", "RATING").show()

# COMMAND ----------

df_con_popularidad = df.withColumn(
    "popularidad",
    when(col("VOTES") > 100000, "Muy alta")
    .when(col("VOTES") >= 10000, "Alta")
    .when(col("VOTES") >= 1000, "Media")
    .otherwise("Baja")
)
df_con_popularidad.filter(df_con_popularidad["VOTES"] == "Alta").show()

# COMMAND ----------

