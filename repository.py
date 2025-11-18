from typing import List, Optional
from sqlmodel import Session, select
from models import (
    Auto, AutoCreate, AutoUpdate,
    Venta, VentaCreate, VentaUpdate
)

# --- Auto Repository ---

class AutoRepository:
    def __init__(self, session: Session):
        self.session = session

    def create(self, auto_data: AutoCreate) -> Auto:
        auto = Auto.from_orm(auto_data)
        self.session.add(auto)
        self.session.commit()
        self.session.refresh(auto)
        return auto

    def get_by_id(self, auto_id: int) -> Optional[Auto]:
        return self.session.get(Auto, auto_id)

    def get_all(self, skip: int, limit: int) -> List[Auto]:
        return self.session.exec(select(Auto).offset(skip).limit(limit)).all()

    def update(self, auto_id: int, auto_update: AutoUpdate) -> Optional[Auto]:
        auto = self.get_by_id(auto_id)
        if not auto:
            return None
        for key, value in auto_update.dict(exclude_unset=True).items():
            setattr(auto, key, value)
        self.session.add(auto)
        self.session.commit()
        self.session.refresh(auto)
        return auto

    def delete(self, auto_id: int) -> bool:
        auto = self.get_by_id(auto_id)
        if auto:
            self.session.delete(auto)
            self.session.commit()
            return True
        return False

    def get_by_chasis(self, numero_chasis: str) -> Optional[Auto]:
        return self.session.exec(
            select(Auto).where(Auto.numero_chasis == numero_chasis)
        ).first()

# --- Venta Repository ---

class VentaRepository:
    def __init__(self, session: Session):
        self.session = session

    def create(self, venta_data: VentaCreate) -> Venta:
        venta = Venta.from_orm(venta_data)
        self.session.add(venta)
        self.session.commit()
        self.session.refresh(venta)
        return venta

    def get_by_id(self, venta_id: int) -> Optional[Venta]:
        return self.session.get(Venta, venta_id)

    def get_all(self, skip: int, limit: int) -> List[Venta]:
        return self.session.exec(select(Venta).offset(skip).limit(limit)).all()

    def update(self, venta_id: int, venta_update: VentaUpdate) -> Optional[Venta]:
        venta = self.get_by_id(venta_id)
        if not venta:
            return None
        for key, value in venta_update.dict(exclude_unset=True).items():
            setattr(venta, key, value)
        self.session.add(venta)
        self.session.commit()
        self.session.refresh(venta)
        return venta

    def delete(self, venta_id: int) -> bool:
        venta = self.get_by_id(venta_id)
        if venta:
            self.session.delete(venta)
            self.session.commit()
            return True
        return False

    def get_by_auto_id(self, auto_id: int) -> List[Venta]:
        return self.session.exec(
            select(Venta).where(Venta.auto_id == auto_id)
        ).all()

    def get_by_comprador(self, nombre: str) -> List[Venta]:
        return self.session.exec(
            select(Venta).where(Venta.nombre_comprador.contains(nombre))
        ).all()