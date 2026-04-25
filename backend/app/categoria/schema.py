from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime


class CategoriaCreate(SQLModel):
    nombre: str = Field(max_length=100)
    descripcion: Optional[str] = None
    imagen_url: Optional[str] = None
    parent_id: Optional[int] = None  


class CategoriaUpdate(SQLModel):
    nombre: Optional[str] = Field(default=None, max_length=100)
    descripcion: Optional[str] = None
    imagen_url: Optional[str] = None
    parent_id: Optional[int] = None


class CategoriaRead(SQLModel):
    id: int
    nombre: str
    descripcion: Optional[str] = None
    imagen_url: Optional[str] = None
    parent_id: Optional[int] = None
    created_at: datetime
    updated_at: datetime

    # Esto le dice a Pydantic que puede leer los datos directamente
    # desde un objeto ORM (como el Model de SQLModel), no solo desde dicts.
    model_config = {"from_attributes": True}
