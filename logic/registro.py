from data.database import conectar

def guardar_registro(padre, hijos):
    """
    Guarda el padre y los hijos en la base de datos.
    Esta función asume que los datos ya han sido validados.
    """
    conn = conectar()
    cursor = conn.cursor()
    
    try:
        # Insertar padre
        cursor.execute("""
            INSERT INTO padre (dni, nombre, apellido, direccion, telefono, emergencia, correo, tarjeta, ocupacion, seguro, convivencia)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            padre["dni"],
            padre["nombre"],
            padre["apellido"],
            padre["direccion"],
            padre["telefono"],
            padre["emergencia"],
            padre["correo"],
            padre["tarjeta"],
            padre["ocupacion"],
            padre["seguro"],
            padre["convivencia"]
        ))

        # Insertar hijos
        for hijo in hijos:
            cursor.execute("""
                INSERT INTO hijo (dni_padre, nombre, apellido, grado, seccion, nivel, hemoglobina, traslado, seguro)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                padre["dni"],
                hijo["nombre"],
                hijo["apellido"],
                hijo["grado"],
                hijo["seccion"],
                hijo["nivel"],
                hijo["hemoglobina"],
                hijo["traslado"],
                hijo["seguro"]
            ))

        conn.commit()
    
    except Exception as e:
        conn.rollback() # Deshacer cambios si algo falla
        raise e # Relanzar la excepción para que el ViewModel la atrape
    
    finally:
        conn.close()