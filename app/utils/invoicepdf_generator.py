import os
import pdfkit
import jinja2
import uuid
from datetime import datetime
from openpyxl import Workbook, load_workbook
import locale
import smtplib
from email.message import EmailMessage
""" from app.utils.drive_uploader import subir_excel_a_drive """

# Configurar idioma español
locale.setlocale(locale.LC_TIME, 'Spanish_Colombia.1252')  # Windows

#  Jinja2 template loader
env = jinja2.Environment(loader=jinja2.FileSystemLoader("app/templates"))

#  Configuración de wkhtmltopdf
path_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
config = pdfkit.configuration(wkhtmltopdf=path_wkhtmltopdf)

# Carpeta de salida
facturas_dir = "facturas"
excel_path = os.path.join(facturas_dir, "facturas.xlsx")

def generar_pdf_factura(data: dict, filename=None):
    os.makedirs(facturas_dir, exist_ok=True)

    logo_path = "file:///" + os.path.abspath("app/static/images/tecnology-company.png").replace("\\", "/")
    data["logo_path"] = logo_path

    if isinstance(data.get("issue_date"), (datetime, str)):
        issue_date = data["issue_date"]
        if isinstance(issue_date, str):
            issue_date = datetime.fromisoformat(issue_date)
        data["issue_date"] = issue_date.strftime("%d de %B del %Y")

    if isinstance(data.get("due_date"), (datetime, str)):
        due_date = data["due_date"]
        if isinstance(due_date, str):
            due_date = datetime.fromisoformat(due_date)
        data["due_date"] = due_date.strftime("%d de %B del %Y")

    template = env.get_template("invoice_template.html")
    html = template.render(data)

    if not filename:
        filename = f"factura_{uuid.uuid4().hex[:8]}.pdf"

    options = {
        "enable-local-file-access": None
    }

    output_path = os.path.join(facturas_dir, filename)
    pdfkit.from_string(html, output_path, configuration=config, options=options)

    return output_path

def registrar_en_excel(data: dict):
    os.makedirs(facturas_dir, exist_ok=True)

    if not os.path.exists(excel_path):
        wb = Workbook()
        ws = wb.active
        ws.title = "Facturas"
        ws.append([
            "Fecha Emisión", "Fecha de Vencimiento", "Cliente", "Documento", "Subtotal", "IVA", "Total", "Notas"
        ])
    else:
        wb = load_workbook(excel_path)
        ws = wb["Facturas"]

    # Convertir fechas
    issue_date = data.get("issue_date")
    issue_date_str = ""
    if isinstance(issue_date, datetime):
        issue_date_str = issue_date.strftime("%Y-%m-%d")
    elif isinstance(issue_date, str):
        try:
            issue_date = datetime.fromisoformat(issue_date)
            issue_date_str = issue_date.strftime("%Y-%m-%d")
        except:
            issue_date_str = issue_date

    due_date = data.get("due_date")
    due_date_str = ""
    if isinstance(due_date, datetime):
        due_date_str = due_date.strftime("%Y-%m-%d")
    elif isinstance(due_date, str):
        try:
            due_date = datetime.fromisoformat(due_date)
            due_date_str = due_date.strftime("%Y-%m-%d")
        except:
            due_date_str = due_date

    ws.append([
        issue_date_str,
        due_date_str,
        data.get("client_name"),
        data.get("client_document"),
        data.get("subtotal"),
        data.get("tax"),
        data.get("total"),
        data.get("notes")
    ])

    wb.save(excel_path)
    """ subir_excel_a_drive(excel_path) """


def enviar_factura_por_email(destinatario, archivo_pdf, asunto="Factura", cuerpo="Adjunto encontrará su factura."):
    remitente = os.getenv("EMAIL_USER")
    contraseña = os.getenv("EMAIL_PASSWORD")

    msg = EmailMessage()
    msg["Subject"] = asunto
    msg["From"] = remitente
    msg["To"] = destinatario
    msg.set_content(cuerpo)

    with open(archivo_pdf, "rb") as f:
        contenido_pdf = f.read()
        msg.add_attachment(contenido_pdf, maintype="application", subtype="pdf", filename=os.path.basename(archivo_pdf))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(remitente, contraseña)
        smtp.send_message(msg)

