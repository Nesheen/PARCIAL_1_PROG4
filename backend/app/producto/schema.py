from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
from app.categoria.schema import CategoriaRead
from app.ingrediente.schema import IngredienteRead


class ProductoCreate(SQLModel):
    nombre: str = Field(max_length=150)
    descripcion: Optional[str] = None
    precio_base: float = Field(ge=0)
    imagenes_url: Optional[str] = None
    stock_cantidad: int = Field(default=0, ge=0)
    disponible: bool = True


class ProductoUpdate(SQLModel):
    nombre: Optional[str] = Field(default=None, max_length=150)
    descripcion: Optional[str] = None
    precio_base: Optional[float] = Field(default=None, ge=0)
    imagenes_url: Optional[str] = None
    stock_cantidad: Optional[int] = Field(default=None, ge=0)
    disponible: Optional[bool] = None


class ProductoRead(SQLModel):
    """
    El Read de Producto es el más completo: incluye las listas de
    categorías e ingredientes asociados. uso CategoriaRead e
    IngredienteRead (no los Models) para mantener la respuesta plana
    y predecible, cosa de evitar posibles bucles anidados.
    """
    id: int
    nombre: str
    descripcion: Optional[str] = None
    precio_base: float
    imagenes_url: Optional[str] = None
    stock_cantidad: int
    disponible: bool
    created_at: datetime
    updated_at: datetime
    categorias: list[CategoriaRead] = []
    ingredientes: list[IngredienteRead] = []

    model_config = {"from_attributes": True}
