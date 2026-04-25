from datetime import datetime
from sqlmodel import Session, select
from app.categoria.model import Categoria
from app.categoria.schema import CategoriaCreate, CategoriaUpdate


class CategoriaRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self) -> list[Categoria]:
        statement = select(Categoria).where(Categoria.deleted_at.is_(None))
        return self.session.exec(statement).all()

    def get_by_id(self, categoria_id: int) -> Categoria | None:
        categoria = self.session.get(Categoria, categoria_id)
        if categoria is None or categoria.deleted_at is not None:
            return None
        return categoria

    def create(self, data: CategoriaCreate) -> Categoria:
        categoria = Categoria(**data.model_dump())
        self.session.add(categoria)
        # Sin commit: el UoW decide cuándo persiste todo.
        return categoria

    def update(self, categoria: Categoria, data: CategoriaUpdate) -> Categoria:
        campos = data.model_dump(exclude_unset=True)
        for campo, valor in campos.items():
            setattr(categoria, campo, valor)
        categoria.updated_at = datetime.utcnow()
        self.session.add(categoria)
        return categoria

    def delete(self, categoria: Categoria) -> None:
        # Soft delete: solo marc deleted_at, sin commit.
        categoria.deleted_at = datetime.utcnow()
        self.session.add(categoria)
