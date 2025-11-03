# main.py
from ui.base_window import BaseWindow
from data.database import crear_tablas

crear_tablas()

if __name__ == "__main__":
    app = BaseWindow()
    app.mainloop()