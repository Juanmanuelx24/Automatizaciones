from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date

#Tabla de certificados (Base de datos)

class CertificateBase(BaseModel):
    employee_name: str
    position: str
    document: str
    start_date: date
    end_date: Optional[date] = None
    reason: Optional[str] = "Certificación laboral"
    email: Optional[EmailStr] = None
class CertificateCreate(CertificateBase):
    pass

class CertificateInDB(CertificateBase):
    id: str
