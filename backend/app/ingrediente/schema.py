from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime


class IngredienteCreate(SQLModel):
    nombre: str = Field(max_length=100)
    descripcion: Optional[str] = None
    es_alergeno: bool = False


class IngredienteUpdate(SQLModel):
    nombre: Optional[str] = Field(default=None, max_length=100)
    descripcion: Optional[str] = None
    es_alergeno: Optional[bool] = None


class IngredienteRead(SQLModel):
    id: int
    nombre: str
    descripcion: Optional[str] = None
    es_alergeno: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
