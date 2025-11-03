import customtkinter as ctk
from tkinter import messagebox
from viewmodels.buscar_viewmodel import BuscarViewModel

class BuscarView(ctk.CTkFrame):
    def __init__(self, parent, app_controller):
        super().__init__(parent, fg_color="#FFFFFF")

        # Guardamos el controlador de la App (BaseWindow)
        self.app_controller = app_controller
        
        # Creamos la instancia del ViewModel
        self.view_model = BuscarViewModel()

        ctk.CTkLabel(self, text="Buscar Registro", font=("Arial", 20)).pack(pady=10)

        # 🔍 Fila de búsqueda
        buscar_frame = ctk.CTkFrame(self, fg_color="#FFFFFF")
        buscar_frame.pack(pady=10)

        ctk.CTkLabel(buscar_frame, text="Buscar por:", width=80, anchor="w").pack(side="left", padx=(0, 10))
        self.tipo_busqueda_menu = ctk.CTkOptionMenu(buscar_frame, values=["DNI", "Tarjeta"], width=100)
        self.tipo_busqueda_menu.set("DNI")
        self.tipo_busqueda_menu.pack(side="left", padx=5)

        self.entry_valor = ctk.CTkEntry(buscar_frame, width=180)
        self.entry_valor.pack(side="left", padx=5)

        btn_buscar = ctk.CTkButton(buscar_frame, text="Buscar", fg_color="#1976D2", hover_color="#1565C0", command=self.buscar)
        btn_buscar.pack(side="left", padx=5)

        btn_cancelar = ctk.CTkButton(buscar_frame, text="Cancelar", fg_color="#9E9E9E", hover_color="#757575", command=self.cancelar_busqueda)
        btn_cancelar.pack(side="left", padx=5)

        # 🧾 Área de resultados
        self.resultado_frame = ctk.CTkFrame(self, fg_color="#FFFFFF")
        self.resultado_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def buscar(self):
        tipo = self.tipo_busqueda_menu.get()
        valor = self.entry_valor.get().strip()

        self.limpiar_resultado()

        # Llamamos al ViewModel
        resultado = self.view_model.buscar(tipo, valor)

        if resultado["encontrado"]:
            self.mostrar_resultado(resultado["texto_formateado"])
        else:
            messagebox.showerror("Error", resultado["mensaje_error"])

    def cancelar_busqueda(self):
        self.entry_valor.delete(0, "end")
        self.limpiar_resultado()

    def limpiar_resultado(self):
        for widget in self.resultado_frame.winfo_children():
            widget.destroy()
    
    def imprimir_pdf(self):
        # Llama al viewmodel para generar el PDF
        resultado = self.view_model.generar_pdf()
        if not resultado["exito"]:
            messagebox.showerror("Error", resultado["mensaje"])

    def modificar_registro(self):

        if self.view_model.datos_cacheados:
            self.app_controller.go_to_modificar(self.view_model.datos_cacheados)
        else:
            messagebox.showerror("Error", "No hay datos cargados para modificar.")

    # ✅ --- NUEVO MÉTODO ---
    def eliminar_registro(self):
        """
        Muestra una confirmación y, si es afirmativa,
        llama al ViewModel para eliminar el registro.
        """
        # 1. Pedir confirmación
        confirmar = messagebox.askyesno(
            "Confirmar Eliminación",
            "¿Está seguro de que desea eliminar este registro?\nPadre e hijos serán borrados permanentemente.\nEsta acción no se puede deshacer."
        )

        if not confirmar:
            return

        resultado = self.view_model.eliminar_registro_actual()

        if resultado["exito"]:
            messagebox.showinfo("Éxito", resultado["mensaje"])
            self.limpiar_resultado()
        else:
            messagebox.showerror("Error", resultado["mensaje"])


    def mostrar_resultado(self, texto_formateado):
        # Limpiar antes de mostrar
        self.limpiar_resultado()

        # Crear el CTkTextbox
        resumen_texto = ctk.CTkTextbox(self.resultado_frame, width=600, height=300, font=("Segoe UI", 14))
        resumen_texto.pack(pady=10)
        resumen_texto.insert("0.0", texto_formateado)
        resumen_texto.configure(state="disabled")
        
        botones_frame = ctk.CTkFrame(self.resultado_frame, fg_color="#FFFFFF")
        botones_frame.pack(pady=10)
        
        # Botón Imprimir
        btn_pdf = ctk.CTkButton(
            botones_frame, text="🖨 Imprimir",
            fg_color="#388E3C", hover_color="#2E7D32",
            command=self.imprimir_pdf
        )
        btn_pdf.pack(side="left", padx=10)
        
        # Botón Modificar
        btn_modificar = ctk.CTkButton(
            botones_frame, text="✏️ Modificar",
            fg_color="#F57C00", hover_color="#EF6C00",
            command=self.modificar_registro
        )
        btn_modificar.pack(side="left", padx=10)

        btn_eliminar = ctk.CTkButton(
            botones_frame, text="✖ Eliminar",
            fg_color="#D32F2F", hover_color="#B71C1C",
            command=self.eliminar_registro
        )
        btn_eliminar.pack(side="left", padx=10)