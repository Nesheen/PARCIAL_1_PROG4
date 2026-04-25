from app.producto.model import Producto
from app.producto.schema import ProductoCreate, ProductoUpdate
from app.core.unit_of_work import UnitOfWork


class ProductoService:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    def get_all(self) -> list[Producto]:
        with self.uow as uow:
            return uow.productos.get_all()

    def get_by_id(self, producto_id: int) -> Producto | None:
        with self.uow as uow:
            return uow.productos.get_by_id(producto_id)

    def create(self, data: ProductoCreate) -> Producto:
        with self.uow as uow:
            return uow.productos.create(data)

    def update(self, producto_id: int, data: ProductoUpdate) -> Producto | None:
        with self.uow as uow:
            producto = uow.productos.get_by_id(producto_id)
            if producto is None:
                return None
            return uow.productos.update(producto, data)

    def delete(self, producto_id: int) -> bool:
        with self.uow as uow:
            producto = uow.productos.get_by_id(producto_id)
            if producto is None:
                return False
            uow.productos.delete(producto)
            return True

    # --- Gestión de Categorías ---

    def agregar_categoria(self, producto_id: int, categoria_id: int, es_principal: bool = False) -> bool:
        with self.uow as uow:
            # Verificamos que producto y categoría existan.
            if uow.productos.get_by_id(producto_id) is None:
                return False
            if uow.categorias.get_by_id(categoria_id) is None:
                return False
            # Verificamos que el link no exista ya (sin duplicados).
            if uow.productos.get_link_categoria(producto_id, categoria_id) is not None:
                return False
            uow.productos.agregar_categoria(producto_id, categoria_id, es_principal)
            return True

    def quitar_categoria(self, producto_id: int, categoria_id: int) -> bool:
        with self.uow as uow:
            link = uow.productos.get_link_categoria(producto_id, categoria_id)
            if link is None:
                return False
            uow.productos.quitar_categoria(link)
            return True

    # --- Gestión de Ingredientes ---

    def agregar_ingrediente(self, producto_id: int, ingrediente_id: int, es_removible: bool = False) -> bool:
        with self.uow as uow:
            if uow.productos.get_by_id(producto_id) is None:
                return False
            if uow.ingredientes.get_by_id(ingrediente_id) is None:
                return False
            if uow.productos.get_link_ingrediente(producto_id, ingrediente_id) is not None:
                return False
            uow.productos.agregar_ingrediente(producto_id, ingrediente_id, es_removible)
            return True

    def quitar_ingrediente(self, producto_id: int, ingrediente_id: int) -> bool:
        with self.uow as uow:
            link = uow.productos.get_link_ingrediente(producto_id, ingrediente_id)
            if link is None:
                return False
            uow.productos.quitar_ingrediente(link)
            return True
