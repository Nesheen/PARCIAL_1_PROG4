from datetime import datetime
from sqlmodel import Session, select
from app.ingrediente.model import Ingrediente
from app.ingrediente.schema import IngredienteCreate, IngredienteUpdate


class IngredienteRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self) -> list[Ingrediente]:
        statement = select(Ingrediente)
        return self.session.exec(statement).all()

    def get_by_id(self, ingrediente_id: int) -> Ingrediente | None:
        return self.session.get(Ingrediente, ingrediente_id)

    def create(self, data: IngredienteCreate) -> Ingrediente:
        ingrediente = Ingrediente(**data.model_dump())
        self.session.add(ingrediente)
        return ingrediente

    def update(self, ingrediente: Ingrediente, data: IngredienteUpdate) -> Ingrediente:
        campos = data.model_dump(exclude_unset=True)
        for campo, valor in campos.items():
            setattr(ingrediente, campo, valor)
        ingrediente.updated_at = datetime.utcnow()
        self.session.add(ingrediente)
        return ingrediente

    def delete(self, ingrediente: Ingrediente) -> None:
        # Hard delete: ingrediente no tiene soft delete.
        self.session.delete(ingrediente)
