from fastapi import APIRouter, HTTPException
from app.schemas.certificate import CertificateCreate
from app.services.certificate_generator import insert_certificate

router = APIRouter(prefix="/api/v1/certificates", tags=["certificates"])

@router.post("/certificates")
async def create_certificate(certificate: CertificateCreate):
    result = await insert_certificate(certificate.dict())
    if result.inserted_id:
        return {"message": "Certificado guardado exitosamente", "id": str(result.inserted_id)}
    raise HTTPException(status_code=500, detail="Error al guardar el certificado")
