""" import os
from dotenv import load_dotenv
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from app.utils.aplicar_estilos_excel import aplicar_estilos_excel

# 🔹 Cargar variables del archivo .env
load_dotenv()

SCOPES = [os.getenv("GOOGLE_SCOPES")]

def authenticate_drive():
    creds = Credentials(
        token=os.getenv("GOOGLE_ACCESS_TOKEN"),
        refresh_token=os.getenv("GOOGLE_REFRESH_TOKEN"),
        token_uri=os.getenv("GOOGLE_TOKEN_URI"),
        client_id=os.getenv("GOOGLE_CLIENT_ID"),
        client_secret=os.getenv("GOOGLE_CLIENT_SECRET"),
        scopes=SCOPES
    )
    return creds


def get_or_create_folder(service, folder_name):
    response = service.files().list(
        q=f"name='{folder_name}' and mimeType='application/vnd.google-apps.folder' and trashed=false",
        spaces='drive',
        fields='files(id, name)'
    ).execute()

    folders = response.get('files', [])
    if folders:
        return folders[0]['id']

    # Crear carpeta si no existe
    folder_metadata = {
        'name': folder_name,
        'mimeType': 'application/vnd.google-apps.folder'
    }
    folder = service.files().create(body=folder_metadata, fields='id').execute()
    return folder.get('id')


def subir_excel_a_drive(local_path="facturas/registros_facturas.xlsx", folder_name="FACTURAS"):

    # ✅ Aplicar estilos antes de subir
    aplicar_estilos_excel(local_path)

    creds = authenticate_drive()
    service = build('drive', 'v3', credentials=creds)

    folder_id = get_or_create_folder(service, folder_name)

    # Buscar si ya existe un archivo con ese nombre en la carpeta
    query = (
        f"name='{os.path.basename(local_path)}' and "
        f"'{folder_id}' in parents and trashed=false"
    )
    results = service.files().list(q=query, spaces='drive', fields='files(id, name)').execute()
    files = results.get('files', [])

    media = MediaFileUpload(local_path, mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')

    if files:
        # Si existe, actualizar el archivo
        file_id = files[0]['id']
        updated_file = service.files().update(
            fileId=file_id,
            media_body=media
        ).execute()
        print(f"♻️ Archivo actualizado en Google Drive con ID: {updated_file.get('id')}")
    else:
        # Si no existe, crearlo
        file_metadata = {
            'name': os.path.basename(local_path),
            'parents': [folder_id]
        }
        file = service.files().create(
            body=file_metadata,
            media_body=media,
            fields='id'
        ).execute()
        print(f"✅ Archivo subido a Google Drive con ID: {file.get('id')}")
 """