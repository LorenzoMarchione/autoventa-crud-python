from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from database import get_session
from repository import VentaRepository, AutoRepository
from models import (
    VentaCreate, VentaUpdate,
    VentaResponse, VentaResponseWithAuto
)

router = APIRouter(prefix="/ventas", tags=["Ventas"])

@router.post("/", response_model=VentaResponse, status_code=201)
def create_venta(venta: VentaCreate, session: Session = Depends(get_session)):
    auto_repo = AutoRepository(session)
    if not auto_repo.get_by_id(venta.auto_id):
        raise HTTPException(404, "Auto no encontrado")
    repo = VentaRepository(session)
    return repo.create(venta)

@router.get("/", response_model=list[VentaResponse])
def read_ventas(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    session: Session = Depends(get_session)
):
    repo = VentaRepository(session)
    return repo.get_all(skip, limit)

@router.get("/{venta_id}", response_model=VentaResponse)
def read_venta(venta_id: int, session: Session = Depends(get_session)):
    repo = VentaRepository(session)
    venta = repo.get_by_id(venta_id)
    if not venta:
        raise HTTPException(404, "Venta no encontrada")
    return venta

@router.put("/{venta_id}", response_model=VentaResponse)
def update_venta(
    venta_id: int, venta_update: VentaUpdate, session: Session = Depends(get_session)
):
    repo = VentaRepository(session)
    venta = repo.update(venta_id, venta_update)
    if not venta:
        raise HTTPException(404, "Venta no encontrada")
    return venta

@router.delete("/{venta_id}", status_code=204)
def delete_venta(venta_id: int, session: Session = Depends(get_session)):
    repo = VentaRepository(session)
    if not repo.delete(venta_id):
        raise HTTPException(404, "Venta no encontrada")

@router.get("/auto/{auto_id}", response_model=list[VentaResponse])
def get_ventas_by_auto(auto_id: int, session: Session = Depends(get_session)):
    repo = VentaRepository(session)
    return repo.get_by_auto_id(auto_id)

@router.get("/comprador/{nombre}", response_model=list[VentaResponse])
def get_ventas_by_comprador(nombre: str, session: Session = Depends(get_session)):
    repo = VentaRepository(session)
    return repo.get_by_comprador(nombre)

@router.get("/{venta_id}/with-auto", response_model=VentaResponseWithAuto)
def get_venta_with_auto(venta_id: int, session: Session = Depends(get_session)):
    repo = VentaRepository(session)
    venta = repo.get_by_id(venta_id)
    if not venta:
        raise HTTPException(404, "Venta no encontrada")
    return venta