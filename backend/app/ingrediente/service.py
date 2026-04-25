from app.ingrediente.model import Ingrediente
from app.ingrediente.schema import IngredienteCreate, IngredienteUpdate
from app.core.unit_of_work import UnitOfWork


class IngredienteService:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    def get_all(self) -> list[Ingrediente]:
        with self.uow as uow:
            return uow.ingredientes.get_all()

    def get_by_id(self, ingrediente_id: int) -> Ingrediente | None:
        with self.uow as uow:
            return uow.ingredientes.get_by_id(ingrediente_id)

    def create(self, data: IngredienteCreate) -> Ingrediente:
        with self.uow as uow:
            return uow.ingredientes.create(data)

    def update(self, ingrediente_id: int, data: IngredienteUpdate) -> Ingrediente | None:
        with self.uow as uow:
            ingrediente = uow.ingredientes.get_by_id(ingrediente_id)
            if ingrediente is None:
                return None
            return uow.ingredientes.update(ingrediente, data)

    def delete(self, ingrediente_id: int) -> bool:
        with self.uow as uow:
            ingrediente = uow.ingredientes.get_by_id(ingrediente_id)
            if ingrediente is None:
                return False
            uow.ingredientes.delete(ingrediente)
            return True
