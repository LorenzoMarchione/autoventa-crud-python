from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from database import get_session
from repository import AutoRepository
from models import (
    AutoCreate, AutoUpdate,
    AutoResponse, AutoResponseWithVentas
)

router = APIRouter(prefix="/autos", tags=["Autos"])

@router.post("/", response_model=AutoResponse, status_code=201)
def create_auto(auto: AutoCreate, session: Session = Depends(get_session)):
    repo = AutoRepository(session)
    if repo.get_by_chasis(auto.numero_chasis):
        raise HTTPException(400, "Número de chasis ya registrado")
    return repo.create(auto)

@router.get("/", response_model=list[AutoResponse])
def read_autos(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    session: Session = Depends(get_session)
):
    repo = AutoRepository(session)
    return repo.get_all(skip, limit)

@router.get("/{auto_id}", response_model=AutoResponse)
def read_auto(auto_id: int, session: Session = Depends(get_session)):
    repo = AutoRepository(session)
    auto = repo.get_by_id(auto_id)
    if not auto:
        raise HTTPException(404, "Auto no encontrado")
    return auto

@router.put("/{auto_id}", response_model=AutoResponse)
def update_auto(
    auto_id: int, auto_update: AutoUpdate, session: Session = Depends(get_session)
):
    repo = AutoRepository(session)
    auto = repo.update(auto_id, auto_update)
    if not auto:
        raise HTTPException(404, "Auto no encontrado")
    return auto

@router.delete("/{auto_id}", status_code=204)
def delete_auto(auto_id: int, session: Session = Depends(get_session)):
    repo = AutoRepository(session)
    if not repo.delete(auto_id):
        raise HTTPException(404, "Auto no encontrado")

@router.get("/chasis/{numero_chasis}", response_model=AutoResponse)
def get_auto_by_chasis(numero_chasis: str, session: Session = Depends(get_session)):
    repo = AutoRepository(session)
    auto = repo.get_by_chasis(numero_chasis)
    if not auto:
        raise HTTPException(404, "Auto no encontrado")
    return auto

@router.get("/{auto_id}/with-ventas", response_model=AutoResponseWithVentas)
def get_auto_with_ventas(auto_id: int, session: Session = Depends(get_session)):
    repo = AutoRepository(session)
    auto = repo.get_by_id(auto_id)
    if not auto:
        raise HTTPException(404, "Auto no encontrado")
    return auto