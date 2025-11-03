import re
from data.database import conectar

def dni_o_tarjeta_existente(dni, tarjeta, ignorar_dni=None):
    """
    Verifica si un DNI o Tarjeta ya existen en la base de datos.
    
    :param dni: DNI a verificar
    :param tarjeta: Tarjeta a verificar
    :param ignorar_dni: Si se provee, excluye este DNI de la búsqueda 
                        (útil para la función de modificar)
    """
    conn = conectar()
    cursor = conn.cursor()
    
    query = "SELECT dni FROM padre WHERE (dni = ? OR tarjeta = ?)"
    params = [dni, tarjeta]

    if ignorar_dni:
        query += " AND dni != ?"
        params.append(ignorar_dni)
    # ---

    cursor.execute(query, tuple(params))
    existe = cursor.fetchone()
    conn.close()
    
    return existe is not None

def validar_padre(padre):
    """
    Valida los datos del padre.
    Devuelve una lista de strings con los errores.
    """
    errores = []

    # Validar campos vacíos
    campos_obligatorios = ["dni", "nombre", "apellido", "direccion", "telefono", "emergencia", "correo", "tarjeta", "ocupacion"]
    
    for campo in campos_obligatorios:
        valor = padre.get(campo, "")
        if not valor or not valor.strip():
            # Capitalizamos el nombre del campo para el mensaje
            errores.append(f"El campo '{campo.capitalize()}' del padre está vacío.")

    # Validar correo
    correo = padre.get("correo", "")
    if correo and not re.match(r"[^@]+@[^@]+\.[^@]+", correo):
        errores.append("El correo electrónico no tiene un formato válido.")

    return errores # Devuelve la lista de errores

def validar_hijos(hijos):
    """
    Valida la lista de hijos.
    Devuelve una lista de strings con los errores.
    """
    errores = []

    if not hijos:
        errores.append("Debe registrar al menos un hijo.")
        return errores

    for i, hijo in enumerate(hijos, start=1):
        # Todos los campos del hijo son obligatorios
        campos_obligatorios = ["nombre", "apellido", "grado", "seccion", "hemoglobina"]

        for campo in campos_obligatorios:
            valor = hijo.get(campo, "")
            if not valor or not valor.strip():
                errores.append(f"Hijo {i}: El campo '{campo.capitalize()}' está vacío.")

        # Validar hemoglobina numérica
        hemoglobina = hijo.get("hemoglobina", "")
        if hemoglobina:
            try:
                float(hemoglobina)
            except ValueError:
                errores.append(f"Hijo {i}: Hemoglobina debe ser un número (ej: 12.5).")

    return errores # Devuelve la lista de errores

def solo_numeros(valor):
    """ Función de validación para CTkEntry (usada por la Vista) """
    return valor.isdigit() or valor == ""

def es_decimal(valor):
    """ Función de validación para CTkEntry (usada por la Vista) """
    if valor == "":
        return True
    try:
        float(valor)
        return True
    except ValueError:
        return False