# Importa la lógica pura
from logic.busqueda import buscar_en_bd, formatear_resumen, generar_pdf_resumen
from logic.eliminar import eliminar_registro

class BuscarViewModel:

    def __init__(self):
        # Almacenará los datos puros de la última búsqueda exitosa
        self.datos_cacheados = None

    def buscar(self, tipo, valor):
        """
        Orquesta el proceso de búsqueda.
        Valida la entrada, busca en la BD y formatea el resultado.
        """
        # 1. Validación simple
        if not valor.isdigit():
            self.datos_cacheados = None # Limpia caché
            return {
                "encontrado": False, 
                "mensaje_error": f"El campo '{tipo}' debe contener solo números."
            }

        # 2. Llamar a la lógica de BD
        datos = buscar_en_bd(tipo, valor)

        # 3. Procesar el resultado
        if datos:
            # 3a. Éxito: guardar datos y formatear texto
            self.datos_cacheados = datos # Guardamos para el PDF
            texto_formateado = formatear_resumen(datos["padre"], datos["hijos"])
            return {
                "encontrado": True,
                "texto_formateado": texto_formateado
            }
        else:
            # 3b. No encontrado
            self.datos_cacheados = None # Limpia caché
            return {
                "encontrado": False,
                "mensaje_error": "No se encontró ningún registro con ese valor."
            }

    def generar_pdf(self):
        """
        Llama al servicio de generación de PDF con los datos cacheados.
        """
        if not self.datos_cacheados:
            return {
                "exito": False,
                "mensaje": "Error: No hay datos cargados para generar el PDF. Realice una búsqueda primero."
            }
        
        try:
            # Llama a la función de lógica pura
            resultado_pdf = generar_pdf_resumen(
                self.datos_cacheados["padre"], 
                self.datos_cacheados["hijos"]
            )
            return {"exito": True}
        except Exception as e:
            print(f"Error en ViewModel al generar PDF: {e}")
            return {
                "exito": False,
                "mensaje": f"Ocurrió un error al generar el PDF: {e}"
            }

    def eliminar_registro_actual(self):
        """
        Llama al servicio de eliminación con los datos cacheados.
        """
        if not self.datos_cacheados:
            return {
                "exito": False,
                "mensaje": "Error: No hay datos cargados para eliminar. Realice una búsqueda primero."
            }
        
        try:
            dni_a_eliminar = self.datos_cacheados["padre"]["dni"]
            eliminar_registro(dni_a_eliminar)
            
            # Limpiamos la caché interna tras el éxito
            self.datos_cacheados = None
            
            return {
                "exito": True,
                "mensaje": "Registro eliminado correctamente."
            }
        except Exception as e:
            print(f"Error en ViewModel al eliminar: {e}")
            return {
                "exito": False,
                "mensaje": f"Ocurrió un error al eliminar el registro: {e}"
            }