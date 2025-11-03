from data.database import conectar
from tkinter import messagebox

def actualizar_registro(dni_original, padre_data, hijos_data):
    """
    Actualiza un registro existente en la base de datos.
    """
    conn = conectar()
    cursor = conn.cursor()

    try:
        # 1. Actualizar al padre
        cursor.execute("""
            UPDATE padre 
            SET dni = ?, nombre = ?, apellido = ?, direccion = ?, telefono = ?, 
                emergencia = ?, correo = ?, tarjeta = ?, ocupacion = ?, 
                seguro = ?, convivencia = ?
            WHERE dni = ?
        """, (
            padre_data["dni"],
            padre_data["nombre"],
            padre_data["apellido"],
            padre_data["direccion"],
            padre_data["telefono"],
            padre_data["emergencia"],
            padre_data["correo"],
            padre_data["tarjeta"],
            padre_data["ocupacion"],
            padre_data["seguro"],
            padre_data["convivencia"],
            dni_original 
        ))

        # 2. Borrar TODOS los hijos antiguos de este padre
        cursor.execute("DELETE FROM hijo WHERE dni_padre = ?", (padre_data["dni"],))

        # 3. Insertar TODOS los hijos (como si fueran nuevos)
        for hijo in hijos_data:
            cursor.execute("""
                INSERT INTO hijo (dni_padre, nombre, apellido, grado, seccion, nivel, hemoglobina, traslado, seguro)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                padre_data["dni"], # El DNI (potencialmente nuevo) del padre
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
        return True # Indica éxito

    except Exception as e:
        conn.rollback() # Deshace los cambios si algo falla
        print(f"Error al actualizar: {e}")
        messagebox.showerror("Error de Base de Datos", f"No se pudo actualizar el registro: {e}")
        return False # Indica fracaso
        
    finally:
        conn.close()
