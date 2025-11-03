import os
from data.database import conectar
import webbrowser
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm

def buscar_en_bd(tipo, valor):
    """
    Busca en la BD y devuelve los datos puros.
    Esto está perfecto, es lógica de Modelo pura.
    """
    conn = conectar()
    cursor = conn.cursor()

    if tipo == "DNI":
        cursor.execute("SELECT * FROM padre WHERE dni = ?", (valor,))
    elif tipo == "Tarjeta":
        cursor.execute("SELECT * FROM padre WHERE tarjeta = ?", (valor,))
    else:
        conn.close()
        return None

    padre_row = cursor.fetchone()
    if not padre_row:
        conn.close()
        return None

    padre = {
        "dni": padre_row[0],
        "nombre": padre_row[1],
        "apellido": padre_row[2],
        "direccion": padre_row[3],
        "telefono": padre_row[4],
        "emergencia": padre_row[5],
        "correo": padre_row[6],
        "tarjeta": padre_row[7],
        "ocupacion": padre_row[8],
        "seguro": padre_row[9],
        "convivencia": padre_row[10]
    }

    cursor.execute("SELECT * FROM hijo WHERE dni_padre = ?", (padre["dni"],))
    hijos_rows = cursor.fetchall()

    hijos = []
    for row in hijos_rows:
        hijos.append({
            "id": row[0],
            "dni_padre": row[1],
            "nombre": row[2],
            "apellido": row[3],
            "grado": row[4],
            "seccion": row[5],
            "nivel": row[6],
            "hemoglobina": row[7],
            "traslado": row[8],
            "seguro": row[9]
        })

    conn.close()
    return {"padre": padre, "hijos": hijos}

def formatear_resumen(padre, hijos):
    """
    Formatea los datos para mostrarlos en la UI.
    Lo usará el ViewModel.
    """
    texto = (
        f"👤 {padre['nombre']} {padre['apellido']} | 🪪 DNI: {padre['dni']}\n"
        f"📞 Teléfono: {padre['telefono']} | 🆘 Emergencia: {padre['emergencia']}\n"
        f"📧 {padre['correo']} | 💳 Tarjeta: {padre['tarjeta']}\n"
        f"💼 Ocupación: {padre['ocupacion']} | 🏥 Seguro: {padre['seguro']} | 🏠 Convivencia: {padre['convivencia']}\n\n"
        f"👶 Hijos registrados:\n"
    )
    for i, hijo in enumerate(hijos, start=1):
        texto += (
            f"{i}. 🧒 {hijo['nombre']} {hijo['apellido']} — 🎓 Grado {hijo['grado']}, Sección {hijo['seccion']}, {hijo['nivel']}\n"
            f"   🩸 Hemoglobina: {hijo['hemoglobina']} | 🚗 Traslado: {hijo['traslado']} | 🏥 Seguro: {hijo['seguro']}\n"
        )
    return texto

def generar_pdf_resumen(padre, hijos):
    """
    Servicio de exportación de PDF.
    Esto está bien, es una lógica de negocio/servicio.
    """
    try:
        # Crear carpeta segura para reportes
        carpeta_reportes = os.path.join(os.getcwd(), "reportes")
        os.makedirs(carpeta_reportes, exist_ok=True)

        # Nombre del archivo con DNI
        nombre_archivo = f"resumen_{padre['dni']}.pdf"
        ruta_salida = os.path.join(carpeta_reportes, nombre_archivo)

        c = canvas.Canvas(ruta_salida, pagesize=A4)
        width, height = A4

        # Encabezado con imagen
        encabezado_path = os.path.join("image") 
        if os.path.exists(encabezado_path):
            imagen_ancho = width * 0.8
            imagen_x = (width - imagen_ancho) / 2
            c.drawImage(encabezado_path, imagen_x, height - 4 * cm, width=imagen_ancho, height=3 * cm, preserveAspectRatio=True)
        
        c.setFont("Helvetica-Bold", 16)
        c.drawCentredString(width / 2, height - 5 * cm, "I.E. Nº -----")
        c.setFont("Helvetica-Bold", 12)
        c.drawString(2 * cm, height - 6.2 * cm, "Registro de Padre y Alumnos:")

        # Datos del padre
        y = height - 7 * cm
        c.setFont("Helvetica-Bold", 12)
        c.drawString(2 * cm, y, f"Padre: {padre['nombre']} {padre['apellido']} (DNI: {padre['dni']})")
        y -= 0.5 * cm
        c.setFont("Helvetica", 11)
        c.drawString(2 * cm, y, f"Teléfono: {padre['telefono']} | Emergencia: {padre['emergencia']}")
        y -= 0.5 * cm
        c.drawString(2 * cm, y, f"Correo: {padre['correo']} | Tarjeta: {padre['tarjeta']}")
        y -= 0.5 * cm
        c.drawString(2 * cm, y, f"Ocupación: {padre['ocupacion']} | Seguro: {padre['seguro']} | Convivencia: {padre['convivencia']}")

        # Datos de los hijos
        y -= 1 * cm
        c.setFont("Helvetica-Bold", 12)
        c.drawString(2 * cm, y, "Hijos registrados:")
        y -= 0.5 * cm
        c.setFont("Helvetica", 11)
        for i, hijo in enumerate(hijos, start=1):
            c.drawString(2 * cm, y, f"{i}. {hijo['nombre']} {hijo['apellido']} — Grado {hijo['grado']} Sección {hijo['seccion']} ({hijo['nivel']})")
            y -= 0.5 * cm
            c.drawString(2 * cm, y, f"   Hemoglobina: {hijo['hemoglobina']} | Traslado: {hijo['traslado']} | Seguro: {hijo['seguro']}")
            y -= 0.7 * cm
            if y < 3 * cm:
                c.showPage()
                y = height - 2 * cm

        c.save()
        
        ruta_absoluta = os.path.abspath(ruta_salida)
        webbrowser.open_new(f"file://{ruta_absoluta}")
        
        return {"exito": True, "mensaje": f"PDF generado en: {ruta_salida}"}
    
    except Exception as e:
        print(f"Error al generar PDF: {e}")
        return {"exito": False, "mensaje": f"No se pudo generar el PDF: {e}"}