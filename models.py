from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship
from pydantic import validator
import re

# --- Auto Models ---

class AutoBase(SQLModel):
    marca: str = Field(min_length=1, max_length=50)
    modelo: str = Field(min_length=1, max_length=50)
    año: int
    numero_chasis: str = Field(unique=True, index=True)

    @validator("año")
    def validate_year(cls, v):
        current_year = datetime.now().year
        if v < 1900 or v > current_year:
            raise ValueError(f"El año debe estar entre 1900 y {current_year}")
        return v

    @validator("numero_chasis")
    def validate_chasis(cls, v):
        if not re.match(r"^[a-zA-Z0-9]+$", v):
            raise ValueError("El número de chasis debe ser alfanumérico")
        return v

class Auto(AutoBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    ventas: List["Venta"] = Relationship(back_populates="auto")

class AutoCreate(AutoBase):
    pass

class AutoUpdate(SQLModel):
    marca: Optional[str] = None
    modelo: Optional[str] = None
    año: Optional[int] = None
    numero_chasis: Optional[str] = None

class AutoResponse(AutoBase):
    id: int

# --- Venta Models ---

class VentaBase(SQLModel):
    nombre_comprador: str = Field(min_length=1, max_length=100)
    precio: float
    auto_id: int = Field(foreign_key="auto.id")
    fecha_venta: datetime

    @validator("precio")
    def validate_price(cls, v):
        if v <= 0:
            raise ValueError("El precio debe ser mayor a 0")
        return v

    @validator("fecha_venta")
    def validate_future_date(cls, v):
        if v > datetime.now():
            raise ValueError("La fecha de venta no puede ser futura")
        return v

class Venta(VentaBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    auto: Auto = Relationship(back_populates="ventas")

class VentaCreate(VentaBase):
    pass

class VentaUpdate(SQLModel):
    nombre_comprador: Optional[str] = None
    precio: Optional[float] = None
    auto_id: Optional[int] = None
    fecha_venta: Optional[datetime] = None

class VentaResponse(VentaBase):
    id: int

# --- Modelos con relaciones (van al final) ---

class AutoResponseWithVentas(AutoResponse):
    ventas: List[VentaResponse]

class VentaResponseWithAuto(VentaResponse):
    auto: AutoResponse