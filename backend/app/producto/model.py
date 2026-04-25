from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from decimal import Decimal
from datetime import datetime
from app.core.links import ProductoCategoria, ProductoIngrediente

if TYPE_CHECKING:
    from app.categoria.model import Categoria
    from app.ingrediente.model import Ingrediente


class Producto(SQLModel, table=True):

    id: Optional[int] = Field(default=None, primary_key=True)

    nombre: str = Field(max_length=150)
    descripcion: Optional[str] = None

    precio_base: float = Field(decimal_places=2, max_digits=10, ge=0)

    imagenes_url: Optional[str] = None

    stock_cantidad: int = Field(default=0, ge=0)

    disponible: bool = Field(default=True)

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    deleted_at: Optional[datetime] = None

    categorias: list["Categoria"] = Relationship(
        back_populates="productos",
        link_model=ProductoCategoria,
    )

    ingredientes: list["Ingrediente"] = Relationship(
        back_populates="productos",
        link_model=ProductoIngrediente,
    )
