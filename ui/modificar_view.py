import customtkinter as ctk
from tkinter import messagebox
from logic.validacion import solo_numeros, es_decimal
from viewmodels.modificar_viewmodel import ModificarViewModel

class ModificarView(ctk.CTkFrame):

    def __init__(self, parent, app_controller):
        super().__init__(parent, fg_color="#FFFFFF")

        self.app_controller = app_controller
        
        self.view_model = ModificarViewModel()

        self.datos_originales = None
        
        scroll_frame = ctk.CTkScrollableFrame(self, fg_color="#FFFFFF")
        scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)

        ctk.CTkLabel(scroll_frame, text="Modificar Datos del Padre", font=("Arial", 20)).pack(pady=10)

        padre_frame = ctk.CTkFrame(scroll_frame, fg_color="#FFFFFF")
        padre_frame.pack(pady=10)

        columna_izquierda = ctk.CTkFrame(padre_frame, fg_color="#FFFFFF")
        columna_izquierda.pack(side="left", padx=10)

        columna_derecha = ctk.CTkFrame(padre_frame, fg_color="#FFFFFF")
        columna_derecha.pack(side="left", padx=10)

        # Validadores para los Entry
        validar_numero = self.register(solo_numeros)
        self.validar_decimal = self.register(es_decimal)

        # Helper para crear campos
        def campo_horizontal(parent, etiqueta, width=180, validar=False):
            fila = ctk.CTkFrame(parent, fg_color="#FFFFFF")
            fila.pack(fill="x", pady=5)
            ctk.CTkLabel(fila, text=etiqueta, width=80, anchor="w").pack(side="left", padx=(0, 10))
            if validar:
                entrada = ctk.CTkEntry(fila, width=width, validate="key", validatecommand=(validar_numero, "%P"))
            else:
                entrada = ctk.CTkEntry(fila, width=width)
            entrada.pack(side="left")
            return entrada

        # Campos del Padre
        self.entry_dni = campo_horizontal(columna_izquierda, "DNI:", validar=True)
        self.entry_nombre = campo_horizontal(columna_izquierda, "Nombre:")
        self.entry_apellido = campo_horizontal(columna_izquierda, "Apellido:")
        self.entry_direccion = campo_horizontal(columna_izquierda, "Dirección:")
        self.entry_telefono = campo_horizontal(columna_izquierda, "Teléfono 1:", validar=True)

        self.entry_correo = campo_horizontal(columna_derecha, "Correo:")
        self.entry_tarjeta = campo_horizontal(columna_derecha, "N. Tarjeta:", validar=True)
        self.entry_emergencia = campo_horizontal(columna_derecha, "Teléfono 2:", validar=True)
        self.entry_ocupacion = campo_horizontal(columna_derecha, "Ocupación:")

        # Helper para crear menus
        def menu_horizontal(parent, etiqueta, opciones, width=180):
            fila = ctk.CTkFrame(parent, fg_color="#FFFFFF")
            fila.pack(fill="x", pady=5)
            ctk.CTkLabel(fila, text=etiqueta, width=80, anchor="w").pack(side="left", padx=(0, 10))
            menu = ctk.CTkOptionMenu(fila, values=opciones, width=width)
            menu.set(opciones[0])
            menu.pack(side="left")
            return menu
        
        self.seguro_menu = menu_horizontal(columna_derecha, "Seguro:", ["SIS", "EsSalud", "Privado"])
        self.convivencia_menu = menu_horizontal(columna_derecha, "Convivencia:", ["Sí", "No"])

        # Frame de Hijos
        self.hijos_frame = ctk.CTkFrame(scroll_frame, fg_color="#FFFFFF")
        self.hijos_frame.pack(pady=10, fill="x", padx=20)
        ctk.CTkLabel(self.hijos_frame, text="Modificar Datos del Hijo", font=("Arial", 16)).pack(pady=5)
        etiquetas_frame = ctk.CTkFrame(self.hijos_frame, fg_color="#FFFFFF")
        etiquetas_frame.pack(fill="x", pady=(0, 5))
        for texto, ancho in [("Nombre", 120), ("Apellido", 120), ("Grado", 60), ("Sección", 60), ("Nivel", 100), ("Hemoglobina", 90), ("Traslado", 80), ("Seguro", 100)]:
            ctk.CTkLabel(etiquetas_frame, text=texto, width=ancho, anchor="center").pack(side="left", padx=5)

        self.hijo_entries = []
        
        btn_agregar_hijo = ctk.CTkButton(scroll_frame, text="Agregar otro hijo", fg_color="#43A047", hover_color="#388E3C", command=lambda: self.agregar_hijo())
        btn_agregar_hijo.pack(pady=5)

        btn_guardar = ctk.CTkButton(scroll_frame, text="Guardar Cambios", 
                                      fg_color="#F57C00", hover_color="#EF6C00", 
                                      command=self.guardar_cambios)
        btn_guardar.pack(pady=10)
    
    def limpiar_campos(self):
        """ Limpia todos los campos del formulario. """
        self.entry_dni.delete(0, "end")
        self.entry_nombre.delete(0, "end")
        self.entry_apellido.delete(0, "end")
        self.entry_direccion.delete(0, "end")
        self.entry_telefono.delete(0, "end")
        self.entry_correo.delete(0, "end")
        self.entry_tarjeta.delete(0, "end")
        self.entry_emergencia.delete(0, "end")
        self.entry_ocupacion.delete(0, "end")
        self.seguro_menu.set("SIS")
        self.convivencia_menu.set("Sí")

        # Borra todas las filas de hijos
        for hijo in self.hijo_entries:
            hijo["frame"].destroy()
        self.hijo_entries.clear()
        
        # Resetea el viewmodel y los datos cacheados
        self.view_model.cargar_datos_originales(None)
        self.datos_originales = None

    # (Funciones de validación de widget idénticas)
    def validar_grado(self, valor):
        return valor == "" or (valor.isdigit() and len(valor) == 1)

    def validar_seccion(self, valor):
        return valor == "" or (len(valor) == 1 and valor.isalpha())

    def validar_hemoglobina(self, valor):
        if valor == "": return True
        try:
            float(valor); return True
        except ValueError:
            return False

    def agregar_hijo(self, mostrar_boton=True, datos_hijo=None):
        fila = ctk.CTkFrame(self.hijos_frame, fg_color="#FFFFFF")
        fila.pack(fill="x", pady=5)

        vcmd_grado = self.register(self.validar_grado)
        vcmd_seccion = self.register(self.validar_seccion)
        vcmd_hemo = self.register(self.validar_hemoglobina)

        nombre = ctk.CTkEntry(fila, width=120)
        nombre.pack(side="left", padx=5)
        apellido = ctk.CTkEntry(fila, width=120)
        apellido.pack(side="left", padx=5)
        grado = ctk.CTkEntry(fila, width=60, validate="key", validatecommand=(vcmd_grado, "%P"))
        grado.pack(side="left", padx=5)

        seccion_var = ctk.StringVar()
        def forzar_mayuscula(*args):
            valor = seccion_var.get()
            seccion_var.set(valor.upper())
        seccion_var.trace_add("write", forzar_mayuscula)
        seccion = ctk.CTkEntry(fila, width=60, textvariable=seccion_var, validate="key", validatecommand=(vcmd_seccion, "%P"))
        seccion.pack(side="left", padx=5)

        nivel = ctk.CTkOptionMenu(fila, values=["Primaria", "Secundaria"], width=100)
        nivel.pack(side="left", padx=5)
        hemoglobina = ctk.CTkEntry(fila, width=90, validate="key", validatecommand=(vcmd_hemo, "%P"))
        hemoglobina.pack(side="left", padx=5)
        traslado = ctk.CTkOptionMenu(fila, values=["Sí", "No"], width=80)
        traslado.pack(side="left", padx=5)
        seguro = ctk.CTkOptionMenu(fila, values=["SIS", "EsSalud", "Privado"], width=100)
        seguro.pack(side="left", padx=5)

        # Si recibimos datos, los insertamos
        if datos_hijo:
            nombre.insert(0, datos_hijo["nombre"])
            apellido.insert(0, datos_hijo["apellido"])
            grado.insert(0, datos_hijo["grado"])
            seccion.insert(0, datos_hijo["seccion"])
            nivel.set(datos_hijo["nivel"])
            hemoglobina.insert(0, datos_hijo["hemoglobina"])
            traslado.set(datos_hijo["traslado"])
            seguro.set(datos_hijo["seguro"])
        else:
            # Valores por defecto si no hay datos
            nivel.set("Primaria")
            traslado.set("Sí")
            seguro.set("SIS")

        if mostrar_boton:
            def eliminar():
                fila.destroy()
                self.hijo_entries = [h for h in self.hijo_entries if h["frame"] != fila]
            btn_eliminar = ctk.CTkButton(fila, text="✖", width=30, fg_color="#D32F2F", hover_color="#B71C1C", command=eliminar)
            btn_eliminar.pack(side="left", padx=5)

        self.hijo_entries.append({
            "frame": fila, "nombre": nombre, "apellido": apellido, "grado": grado,
            "seccion": seccion, "nivel": nivel, "hemoglobina": hemoglobina,
            "traslado": traslado, "seguro": seguro
        })

    # (Funciones para OBTENER datos idénticas)
    def obtener_datos_padre(self):
        return {
            "dni": self.entry_dni.get().strip(),
            "nombre": self.entry_nombre.get().strip(),
            "apellido": self.entry_apellido.get().strip(),
            "direccion": self.entry_direccion.get().strip(),
            "telefono": self.entry_telefono.get().strip(),
            "emergencia": self.entry_emergencia.get().strip(),
            "correo": self.entry_correo.get().strip(),
            "tarjeta": self.entry_tarjeta.get().strip(),
            "ocupacion": self.entry_ocupacion.get().strip(),
            "seguro": self.seguro_menu.get(),
            "convivencia": self.convivencia_menu.get()
        }

    def obtener_datos_hijos(self):
        hijos = []
        for hijo in self.hijo_entries:
            hijos.append({
                "nombre": hijo["nombre"].get().strip(),
                "apellido": hijo["apellido"].get().strip(),
                "grado": hijo["grado"].get().strip(),
                "seccion": hijo["seccion"].get().strip(),
                "nivel": hijo["nivel"].get(),
                "hemoglobina": hijo["hemoglobina"].get().strip(),
                "traslado": hijo["traslado"].get(),
                "seguro": hijo["seguro"].get()
            })
        return hijos
    
    def cargar_datos(self, datos):
        """
        Este es el método público que BaseWindow llamará.
        Rellena todo el formulario con los datos recibidos.
        """
        # 1. Limpia cualquier dato anterior
        self.limpiar_campos() 
        
        # 2. Guarda los datos y avisa al ViewModel
        self.datos_originales = datos
        self.view_model.cargar_datos_originales(datos)
        
        padre = datos["padre"]
        hijos = datos["hijos"]

        # 3. Rellenar campos del Padre
        self.entry_dni.insert(0, padre["dni"])
        self.entry_nombre.insert(0, padre["nombre"])
        self.entry_apellido.insert(0, padre["apellido"])
        self.entry_direccion.insert(0, padre["direccion"])
        self.entry_telefono.insert(0, padre["telefono"])
        self.entry_correo.insert(0, padre["correo"])
        self.entry_tarjeta.insert(0, padre["tarjeta"])
        self.entry_emergencia.insert(0, padre["emergencia"])
        self.entry_ocupacion.insert(0, padre["ocupacion"])
        self.seguro_menu.set(padre["seguro"])
        self.convivencia_menu.set(padre["convivencia"])

        # 4. Rellenar campos de Hijos
        if hijos:
            for hijo in hijos:
                # Llama a la versión mejorada de agregar_hijo
                self.agregar_hijo(mostrar_boton=True, datos_hijo=hijo)
        else:
            # Si no hay hijos, agregamos una fila vacía
            self.agregar_hijo(mostrar_boton=False)


    def guardar_cambios(self):
        """
        Recoge los datos del formulario y llama al ViewModel para actualizar.
        """
        padre_data = self.obtener_datos_padre()
        hijos_data = self.obtener_datos_hijos()

        # Llama al ViewModel de Modificar
        resultado = self.view_model.actualizar_datos(padre_data, hijos_data)

        if resultado["exito"]:
            messagebox.showinfo("Éxito", resultado["mensaje"])
            # Limpiamos y volvemos a la vista de búsqueda
            self.limpiar_campos()
            self.app_controller.go_to_buscar()
        else:
            messagebox.showerror("Error de Validación", resultado["mensaje"])