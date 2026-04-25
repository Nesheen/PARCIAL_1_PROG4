from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Query, status
from app.categoria.schema import CategoriaCreate, CategoriaRead, CategoriaUpdate
from app.categoria.service import CategoriaService
from app.core.unit_of_work import UnitOfWork

router = APIRouter(prefix="/categorias", tags=["Categorias"])


def get_service() -> CategoriaService:
    return CategoriaService(UnitOfWork())


@router.get("/", response_model=list[CategoriaRead])
def get_all(
    nombre: Annotated[str | None, Query(description="Filtrar por nombre (parcial)")] = None,
    service: CategoriaService = Depends(get_service),
):
    categorias = service.get_all()
    if nombre:
        categorias = [c for c in categorias if nombre.lower() in c.nombre.lower()]
    return categorias


@router.get("/{categoria_id}", response_model=CategoriaRead)
def get_by_id(
    categoria_id: int,
    service: CategoriaService = Depends(get_service),
):
    categoria = service.get_by_id(categoria_id)
    if categoria is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoria no encontrada")
    return categoria


@router.post("/", response_model=CategoriaRead, status_code=status.HTTP_201_CREATED)
def create(
    data: CategoriaCreate,
    service: CategoriaService = Depends(get_service),
):
    return service.create(data)


@router.patch("/{categoria_id}", response_model=CategoriaRead)
def update(
    categoria_id: int,
    data: CategoriaUpdate,
    service: CategoriaService = Depends(get_service),
):
    categoria = service.update(categoria_id, data)
    if categoria is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoria no encontrada")
    return categoria


@router.delete("/{categoria_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(
    categoria_id: int,
    service: CategoriaService = Depends(get_service),
):
    eliminada = service.delete(categoria_id)
    if not eliminada:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoria no encontrada")
