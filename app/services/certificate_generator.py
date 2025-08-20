from app.core.database import db
from app.utils.pdf_generator import generate_certificate_pdf
from app.utils.email_sender import enviar_pdf_por_email
from datetime import datetime
import locale

try:
    locale.setlocale(locale.LC_TIME, 'es_CO.utf8')
except:
    locale.setlocale(locale.LC_TIME, 'Spanish_Colombia.1252')

async def get_employee_by_document(document: str):
    return await db.employees.find_one({"document": document})

async def insert_certificate(data: dict):
    # Convertir fechas
    if not isinstance(data["start_date"], datetime):
        data["start_date"] = datetime.combine(data["start_date"], datetime.min.time())

    if data.get("end_date") and not isinstance(data["end_date"], datetime):
        data["end_date"] = datetime.combine(data["end_date"], datetime.min.time())

    # Insertar en la base de datos
    db_data = data.copy()
    result = await db.certificates.insert_one(db_data)

    # Formatear fechas solo para el PDF
    pdf_data = data.copy()
    pdf_data["start_date"] = pdf_data["start_date"].strftime("el %d de %B del %Y")
    if pdf_data.get("end_date"):
        pdf_data["end_date"] = pdf_data["end_date"].strftime("el %d de %B del %Y")

    # Generar el PDF
    ruta_pdf = f"certificates/{result.inserted_id}.pdf"
    generate_certificate_pdf(pdf_data, output_path=ruta_pdf)

    # Enviar por correo si hay email
    if "email" in data:
        try:
            asunto = "Comprobante Laboral"
            cuerpo = f"Hola {data.get('employee_name', 'usuario')},\n\nAdjunto encontrará su certificado laboral emitido el {pdf_data['start_date']}.\n\nAtentamente,\nSu empresa."
            enviar_pdf_por_email(data["email"], ruta_pdf, asunto, cuerpo)
        except Exception as e:
            print(f"Error al enviar el comprobante por correo: {e}")

    return result
