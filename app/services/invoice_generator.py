from app.core.database import db
from datetime import datetime,date
from app.utils.invoicepdf_generator import generar_pdf_factura, registrar_en_excel

from app.core.database import db
from datetime import datetime, date
from app.utils.invoicepdf_generator import (
    generar_pdf_factura,
    registrar_en_excel,
    enviar_factura_por_email,
)

async def insert_invoice(data: dict):
    # Convertir fechas a datetime si vienen como date
    if "issue_date" in data and isinstance(data["issue_date"], date):
        data["issue_date"] = datetime.combine(data["issue_date"], datetime.min.time())
    if "due_date" in data and isinstance(data["due_date"], date):
        data["due_date"] = datetime.combine(data["due_date"], datetime.min.time())

    # Fecha de registro
    data["issued_date"] = datetime.utcnow()

    # Guardar en la base de datos
    result = await db.invoices.insert_one(data)

    # Generar PDF y registrar en Excel
    ruta_pdf = generar_pdf_factura(data)
    registrar_en_excel(data)

    # Enviar por correo si se incluye "email"
    if "email" in data:
        try:
            # 📩 Asunto y cuerpo personalizados
            asunto = f"Factura de {data.get('client_name')}"
            cuerpo = f"Hola {data.get('client_name')},\n\nAdjunto encontrará la factura emitida el {data.get('issue_date')}.\n\nGracias por su compra."

            enviar_factura_por_email(
                destinatario=data["email"],
                archivo_pdf=ruta_pdf,
                asunto=asunto,
                cuerpo=cuerpo
            )
        except Exception as e:
            print(f" Error al enviar la factura por correo: {e}")

    return {
        "id": str(result.inserted_id),
        "message": "Factura creada correctamente"
    }


async def get_all_invoices():
    invoices = await db.invoices.find().to_list(100)
    return invoices
