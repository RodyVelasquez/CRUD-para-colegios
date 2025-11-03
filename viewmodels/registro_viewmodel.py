from logic.registro import guardar_registro
from logic.validacion import validar_padre, validar_hijos, dni_o_tarjeta_existente

class RegistroViewModel:
    
    def __init__(self):
        pass

    def registrar(self, padre_data, hijos_data):
        """
        Lógica centralizada para registrar un padre y sus hijos.
        Valida los datos y devuelve un diccionario con el resultado.
        """
        
        # 1. Validar Padre
        errores_padre = validar_padre(padre_data)
        if errores_padre:
            mensaje = "Errores en datos del Padre:\n" + "\n".join(errores_padre)
            return {"exito": False, "mensaje": mensaje}

        hijos_reales = [
            hijo for hijo in hijos_data if any(
                hijo[k].strip() for k in ["nombre", "apellido", "grado", "seccion", "hemoglobina"]
            )
        ]

        errores_hijos = validar_hijos(hijos_reales)
        if errores_hijos:
            mensaje = "Errores en datos de Hijos:\n" + "\n".join(errores_hijos)
            return {"exito": False, "mensaje": mensaje}

        # 3. Verificación de duplicados
        if dni_o_tarjeta_existente(padre_data["dni"], padre_data["tarjeta"]):
            return {
                "exito": False, 
                "mensaje": "Ya existe un registro con ese DNI o número de tarjeta."
            }

        # 4. Guardar en Base de Datos
        try:
            # Solo guardamos los hijos que tienen datos
            guardar_registro(padre_data, hijos_reales)
            return {
                "exito": True, 
                "mensaje": "Registro guardado correctamente."
            }
        except Exception as e:
            # Capturar cualquier error de la base de datos
            print(f"Error al guardar: {e}")
            return {
                "exito": False, 
                "mensaje": f"Ocurrió un error al guardar en la base de datos:\n{e}"
            }