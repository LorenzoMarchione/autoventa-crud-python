from fastapi import FastAPI
from database import create_db_and_tables
from autos import router as autos_router
from ventas import router as ventas_router

app = FastAPI(
    title="API CRUD de Ventas de Autos",
    description="Sistema para gestionar autos y sus ventas",
    version="1.0.0"
)

app.include_router(autos_router)
app.include_router(ventas_router)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()