#database.py
import sqlite3

def conectar():
    return sqlite3.connect("registro_padres.db")

def crear_tablas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS padre (
            dni TEXT PRIMARY KEY,
            nombre TEXT,
            apellido TEXT,
            direccion TEXT,
            telefono TEXT,
            emergencia TEXT,
            correo TEXT,
            tarjeta TEXT,
            ocupacion TEXT,    
            seguro TEXT,
            convivencia TEXT
        )
    """)


    cursor.execute("""
        CREATE TABLE IF NOT EXISTS hijo (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dni_padre TEXT,
            nombre TEXT,
            apellido TEXT,
            grado TEXT,
            seccion TEXT,
            nivel TEXT,
            hemoglobina TEXT,
            traslado TEXT,
            seguro TEXT,
            FOREIGN KEY(dni_padre) REFERENCES padre(dni)
        )
    """)

    conn.commit()
    conn.close()