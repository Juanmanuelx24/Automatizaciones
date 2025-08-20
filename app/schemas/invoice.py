from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List
from datetime import date

# Item individual de una factura
class InvoiceItem(BaseModel):
    description: str
    quantity: int
    unit_price: float

# Modelo principal de factura
class Invoice(BaseModel):
    client_name: str
    client_document: str
    issue_date: date
    due_date: Optional[date]
    items: List[InvoiceItem]
    subtotal: float
    tax: float
    total: float
    notes: Optional[str] = None
    email: Optional[EmailStr] = None
# Modelo usado al crear una factura
class InvoiceCreate(Invoice):
    pass
