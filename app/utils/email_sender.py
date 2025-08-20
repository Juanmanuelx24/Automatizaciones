import os
from email.message import EmailMessage
import smtplib

#Funcion para enviar cualquier PDF por email
def enviar_pdf_por_email(destinatario, archivo_pdf, asunto="Documento", cuerpo="Adjunto encontrará su archivo."):
    remitente = os.getenv("EMAIL_USER")
    contraseña = os.getenv("EMAIL_PASSWORD")

    if not remitente or not contraseña:
        raise ValueError("❌ Las credenciales de correo no están configuradas en las variables de entorno")

    msg = EmailMessage()
    msg["Subject"] = asunto
    msg["From"] = remitente
    msg["To"] = destinatario
    msg.set_content(cuerpo)

    with open(archivo_pdf, "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="pdf", filename=os.path.basename(archivo_pdf))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(remitente, contraseña)
        smtp.send_message(msg)
