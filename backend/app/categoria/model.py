from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime
from app.core.links import ProductoCategoria

if TYPE_CHECKING:
    from app.producto.model import Producto


class Categoria(SQLModel, table=True):

    id: Optional[int] = Field(default=None, primary_key=True)

    parent_id: Optional[int] = Field(default=None, foreign_key="categoria.id")

    nombre: str = Field(max_length=100, unique=True)

    descripcion: Optional[str] = None
    imagen_url: Optional[str] = None

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    deleted_at: Optional[datetime] = None

    productos: list["Producto"] = Relationship(
        back_populates="categorias",
        link_model=ProductoCategoria,
    )
