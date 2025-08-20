import os
import pdfkit
import jinja2
from email.message import EmailMessage
import smtplib
# Ruta al ejecutable
path_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
config = pdfkit.configuration(wkhtmltopdf=path_wkhtmltopdf)

env = jinja2.Environment(loader=jinja2.FileSystemLoader("app/templates"))

def generate_certificate_pdf(data, output_path="app/certificates/certificado.pdf"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Rutas absolutas con file:///
    logo_path = "file:///" + os.path.abspath("app/static/images/tecnology-company.png").replace("\\", "/")
    #firma_path = "file:///" + os.path.abspath("app/static/images/firma.png").replace("\\", "/")

    # Agregar las rutas al contexto
    data["logo_path"] = logo_path
    #data["firma_path"] = firma_path

    # Renderizar y exportar PDF
    template = env.get_template("certificate_template.html")
    html_content = template.render(data)
    options = {
    "enable-local-file-access": None  # importante para permitir usar file:///
    }
    pdfkit.from_string(html_content, output_path, configuration=config, options=options)
