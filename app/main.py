from fastapi import FastAPI
from app.api.v1 import certificates
from app.api.v1 import invoices

app = FastAPI(title="Automatización para empresas")
@app.get("/")
async def root():
    return {"message": "Bienvenido a la API de Automatización IA"}

app.include_router(certificates.router)
app.include_router(invoices.router)

