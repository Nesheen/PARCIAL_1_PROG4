from app.categoria.model import Categoria
from app.categoria.schema import CategoriaCreate, CategoriaUpdate
from app.core.unit_of_work import UnitOfWork


class CategoriaService:
    """
    Lógica de negocio para Categoria.
    No sabe nada de HTTP ni de SQL: solo orquesta operaciones
    a través del UnitOfWork, que maneja el commit/rollback.
    """

    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    def get_all(self) -> list[Categoria]:
        with self.uow as uow:
            return uow.categorias.get_all()

    def get_by_id(self, categoria_id: int) -> Categoria | None:
        with self.uow as uow:
            return uow.categorias.get_by_id(categoria_id)

    def create(self, data: CategoriaCreate) -> Categoria:
        with self.uow as uow:
            categoria = uow.categorias.create(data)
            # El commit lo hace __exit__ del UoW automáticamente.
            return categoria

    def update(self, categoria_id: int, data: CategoriaUpdate) -> Categoria | None:
        with self.uow as uow:
            categoria = uow.categorias.get_by_id(categoria_id)
            if categoria is None:
                return None
            return uow.categorias.update(categoria, data)

    def delete(self, categoria_id: int) -> bool:
        with self.uow as uow:
            categoria = uow.categorias.get_by_id(categoria_id)
            if categoria is None:
                return False
            uow.categorias.delete(categoria)
            return True
