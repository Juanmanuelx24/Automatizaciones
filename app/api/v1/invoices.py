from fastapi import APIRouter, HTTPException
from app.schemas.invoice import InvoiceCreate
from app.services.invoice_generator import insert_invoice, get_all_invoices

router = APIRouter(prefix="/api/v1/invoices", tags=["Invoices"])

@router.post("/", status_code=201)
async def create_invoice(invoice: InvoiceCreate):
    return await insert_invoice(invoice.dict())

@router.get("/")
async def list_invoices():
    return await get_all_invoices()
