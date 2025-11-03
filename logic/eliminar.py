import sqlite3
from data.database import conectar

def eliminar_registro(dni_padre):
    """
    Elimina a un padre y a todos sus hijos asociados de la base de datos.
    """
    conn = conectar()
    cursor = conn.cursor()

    try:
        # 1. Eliminar primero a los hijos (por la restricción de FOREIGN KEY)
        cursor.execute("DELETE FROM hijo WHERE dni_padre = ?", (dni_padre,))
        
        # 2. Eliminar al padre
        cursor.execute("DELETE FROM padre WHERE dni = ?", (dni_padre,))
        
        conn.commit()
        
    except sqlite3.Error as e:
        print(f"Error al eliminar el registro: {e}")
        conn.rollback() # Revertir cambios si algo sale mal
    finally:
        conn.close()