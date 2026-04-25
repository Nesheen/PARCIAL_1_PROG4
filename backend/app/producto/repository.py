from datetime import datetime
from sqlmodel import Session, select
from app.producto.model import Producto
from app.producto.schema import ProductoCreate, ProductoUpdate
from app.core.links import ProductoCategoria, ProductoIngrediente


class ProductoRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self) -> list[Producto]:
        statement = select(Producto).where(Producto.deleted_at.is_(None))
        productos = self.session.exec(statement).all()
        # Precargamos relaciones para cada producto mientras la sesión está abierta.
        for p in productos:
            _ = p.categorias
            _ = p.ingredientes
        return productos

    def get_by_id(self, producto_id: int) -> Producto | None:
        producto = self.session.get(Producto, producto_id)
        if producto is None or producto.deleted_at is not None:
            return None
        # Forzamos la carga de relaciones mientras la sesión está abierta,
        # para que los datos estén disponibles después del commit.
        _ = producto.categorias
        _ = producto.ingredientes
        return producto

    def create(self, data: ProductoCreate) -> Producto:
        producto = Producto(**data.model_dump())
        self.session.add(producto)
        # flush asigna el id en la DB sin hacer commit todavía.
        # Luego precargamos las relaciones vacías mientras la sesión está abierta,
        # igual que en get_by_id, para evitar DetachedInstanceError al serializar.
        self.session.flush()
        _ = producto.categorias
        _ = producto.ingredientes
        return producto

    def update(self, producto: Producto, data: ProductoUpdate) -> Producto:
        campos = data.model_dump(exclude_unset=True)
        for campo, valor in campos.items():
            setattr(producto, campo, valor)
        producto.updated_at = datetime.utcnow()
        self.session.add(producto)
        self.session.flush()
        _ = producto.categorias
        _ = producto.ingredientes
        return producto

    def delete(self, producto: Producto) -> None:
        # Soft delete.
        producto.deleted_at = datetime.utcnow()
        self.session.add(producto)

    # --- Gestión de Categorías ---

    def get_link_categoria(self, producto_id: int, categoria_id: int) -> ProductoCategoria | None:
        statement = select(ProductoCategoria).where(
            ProductoCategoria.producto_id == producto_id,
            ProductoCategoria.categoria_id == categoria_id,
        )
        return self.session.exec(statement).first()

    def agregar_categoria(self, producto_id: int, categoria_id: int, es_principal: bool = False) -> ProductoCategoria:
        link = ProductoCategoria(
            producto_id=producto_id,
            categoria_id=categoria_id,
            es_principal=es_principal,
        )
        self.session.add(link)
        return link

    def quitar_categoria(self, link: ProductoCategoria) -> None:
        self.session.delete(link)

    # --- Gestión de Ingredientes ---

    def get_link_ingrediente(self, producto_id: int, ingrediente_id: int) -> ProductoIngrediente | None:
        statement = select(ProductoIngrediente).where(
            ProductoIngrediente.producto_id == producto_id,
            ProductoIngrediente.ingrediente_id == ingrediente_id,
        )
        return self.session.exec(statement).first()

    def agregar_ingrediente(self, producto_id: int, ingrediente_id: int, es_removible: bool = False) -> ProductoIngrediente:
        link = ProductoIngrediente(
            producto_id=producto_id,
            ingrediente_id=ingrediente_id,
            es_removible=es_removible,
        )
        self.session.add(link)
        return link

    def quitar_ingrediente(self, link: ProductoIngrediente) -> None:
        self.session.delete(link)
