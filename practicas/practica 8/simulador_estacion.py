import random
import time
import datetime
import psycopg2
import pyodbc
import mysql.connector
import requests

# --- Configuración de conexiones ---
postgres_conf = {
    "host": "localhost",
    "database": "weatherdb",
    "user": "postgres",
    "password": "tu_password"
}

sqlserver_conf = {
    "driver": "{ODBC Driver 17 for SQL Server}",
    "server": "localhost",
    "database": "weatherdb",
    "uid": "sa",
    "pwd": "tu_password"
}

mysql_conf = {
    "host": "localhost",
    "database": "weatherdb",
    "user": "root",
    "password": "tu_password"
}

API_URL = "http://127.0.0.1:5000/api/meteodata"  # o la URL pública de ngrok

# --- Función para generar datos simulados ---
def generar_datos():
    return {
        "temp": round(random.uniform(15, 35), 2),
        "hum": round(random.uniform(30, 90), 2),
        "press": round(random.uniform(980, 1050), 2),
        "uv": round(random.uniform(0, 10), 2),
        "rain": random.choice([0, 1])
    }

# --- Inserción en cada base de datos ---
def insertar_postgres(data):
    conn = psycopg2.connect(**postgres_conf)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO meteodata (timestamp, temp, hum, press, uv, rain)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (datetime.datetime.utcnow(), data["temp"], data["hum"], data["press"], data["uv"], data["rain"]))
    conn.commit()
    cur.close()
    conn.close()

def insertar_sqlserver(data):
    conn = pyodbc.connect(**sqlserver_conf)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO meteodata (timestamp, temp, hum, press, uv, rain)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (datetime.datetime.utcnow(), data["temp"], data["hum"], data["press"], data["uv"], data["rain"]))
    conn.commit()
    cur.close()
    conn.close()

def insertar_mysql(data):
    conn = mysql.connector.connect(**mysql_conf)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO meteodata (timestamp, temp, hum, press, uv, rain)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (datetime.datetime.utcnow(), data["temp"], data["hum"], data["press"], data["uv"], data["rain"]))
    conn.commit()
    cur.close()
    conn.close()

# --- Envío a la API Flask ---
def enviar_a_api(data):
    try:
        resp = requests.post(API_URL, json=data)
        print("API status:", resp.status_code)
    except Exception as e:
        print("Error al enviar a API:", e)

# --- Simulación continua ---
while True:
    datos = generar_datos()
    print(f"Datos generados: {datos}")

    insertar_postgres(datos)
    insertar_sqlserver(datos)
    insertar_mysql(datos)
    enviar_a_api(datos)

    time.sleep(5)
