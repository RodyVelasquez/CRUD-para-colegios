from logic.validacion import validar_padre, validar_hijos, dni_o_tarjeta_existente
from logic.modificar import actualizar_registro

class ModificarViewModel:

    def __init__(self):
        # Guardará el DNI del registro que se cargó originalmente
        self.dni_original = None

    def cargar_datos_originales(self, datos):
        """
        Almacena el DNI original cuando la vista carga los datos.
        """
        if datos and 'padre' in datos:
            self.dni_original = datos['padre'].get('dni')
        else:
            self.dni_original = None

    def actualizar_datos(self, padre_data, hijos_data):
        """
        Orquesta el proceso de validación y actualización.
        """
        if self.dni_original is None:
            return {
                "exito": False,
                "mensaje": "Error: No se han cargado datos para modificar. Vuelva a buscar."
            }

        # 1. Validar campos
        errores_padre = validar_padre(padre_data)
        errores_hijos = validar_hijos(hijos_data)

        if errores_padre or errores_hijos:
            mensaje = "\n".join(errores_padre + errores_hijos)
            return {
                "exito": False,
                "mensaje": f"Errores de validación:\n{mensaje}"
            }

        if dni_o_tarjeta_existente(padre_data["dni"], padre_data["tarjeta"], ignorar_dni=self.dni_original):
            return {
                "exito": False,
                "mensaje": "Error: El DNI o Tarjeta ingresado ya pertenece a OTRO registro."
            }
        
        exito_actualizacion = actualizar_registro(self.dni_original, padre_data, hijos_data)
        
        if exito_actualizacion:
            self.dni_original = padre_data["dni"]
            return {
                "exito": True,
                "mensaje": "Registro actualizado correctamente."
            }
        else:
            return {
                "exito": False,
                "mensaje": "Ocurrió un error al actualizar la base de datos."
            }