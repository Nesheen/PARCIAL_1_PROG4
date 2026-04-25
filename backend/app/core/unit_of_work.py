from sqlmodel import Session
from app.core.database import engine
from app.categoria.repository import CategoriaRepository
from app.ingrediente.repository import IngredienteRepository
from app.producto.repository import ProductoRepository


class UnitOfWork:
    """
    Implementa el patrón context manager de Python.

    Al entrar en el bloque `with uow:`:
      - Se abre una sesión de base de datos.
      - Se crean los repositories con esa sesión.

    Al salir del bloque `with uow:`:
      - Si no hubo excepción → commit (todo persiste).
      - Si hubo excepción   → rollback (nada persiste).
      - En ambos casos      → la sesión se cierra.

    expire_on_commit=False: los objetos ORM conservan sus valores
    después del commit, para que el router pueda serializarlos.
    """

    def __enter__(self) -> "UnitOfWork":
        self.session = Session(engine, expire_on_commit=False)
        self.categorias = CategoriaRepository(self.session)
        self.ingredientes = IngredienteRepository(self.session)
        self.productos = ProductoRepository(self.session)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            # Algo falló dentro del bloque: descartamos todo.
            self.session.rollback()
        else:
            # Todo salió bien: persistimos todo de una vez.
            self.session.commit()
        self.session.close()
