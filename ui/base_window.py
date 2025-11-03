import customtkinter as ctk
from ui.registrar_view import RegistrarView
from ui.buscar_view import BuscarView
from ui.modificar_view import ModificarView

class BaseWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema Escolar")
        self.geometry("1115x600")
        self.resizable(False, False) 
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        self.configure(fg_color="#FFFFFF")

        self.views = {}

        self.create_sidebar()
        self.create_content_area()

        self.views["registrar"] = RegistrarView(self.content_frame, self)
        self.views["buscar"] = BuscarView(self.content_frame, self)
        self.views["modificar"] = ModificarView(self.content_frame, self)

        self.show_view("registrar")

    def create_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=180, fg_color="#FFF8E1")
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        boton_width = 160

        self.btn_registrar = ctk.CTkButton(
            self.sidebar, text="Registrar", width=boton_width,
            fg_color="#1976D2", hover_color="#1565C0",
            command=lambda: self.show_view("registrar")
        )
        self.btn_registrar.pack(pady=10, anchor="center")

        self.btn_buscar = ctk.CTkButton(
            self.sidebar, text="Buscar", width=boton_width,
            fg_color="#388E3C", hover_color="#2E7D32",
            command=lambda: self.show_view("buscar")
        )
        self.btn_buscar.pack(pady=10, anchor="center")

    def create_content_area(self):
        self.content_frame = ctk.CTkFrame(self, fg_color="#FFFFFF")
        self.content_frame.pack(side="left", fill="both", expand=True)

    def show_view(self, view_name, data=None):
        
        for view in self.views.values():
            view.pack_forget()

        view_to_show = self.views.get(view_name)
        
        if view_to_show:
            view_to_show.pack(fill="both", expand=True)

            if view_name == "modificar" and data:
                view_to_show.cargar_datos(data)
    
    def go_to_modificar(self, data):
        """
        Llamado por BuscarView para cambiar a la pestaña
        Modificar Y pasarle datos.
        """
        self.show_view("modificar", data=data)

    def go_to_buscar(self):
        """
        Llamado por ModificarView después de guardar
        para volver a la búsqueda.
        """
        self.views["buscar"].cancelar_busqueda()
        self.show_view("buscar")