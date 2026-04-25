from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Query, status
from app.ingrediente.schema import IngredienteCreate, IngredienteRead, IngredienteUpdate
from app.ingrediente.service import IngredienteService
from app.core.unit_of_work import UnitOfWork

router = APIRouter(prefix="/ingredientes", tags=["Ingredientes"])


def get_service() -> IngredienteService:
    return IngredienteService(UnitOfWork())


@router.get("/", response_model=list[IngredienteRead])
def get_all(
    es_alergeno: Annotated[bool | None, Query(description="Filtrar solo alergenos")] = None,
    service: IngredienteService = Depends(get_service),
):
    ingredientes = service.get_all()
    if es_alergeno is not None:
        ingredientes = [i for i in ingredientes if i.es_alergeno == es_alergeno]
    return ingredientes


@router.get("/{ingrediente_id}", response_model=IngredienteRead)
def get_by_id(
    ingrediente_id: int,
    service: IngredienteService = Depends(get_service),
):
    ingrediente = service.get_by_id(ingrediente_id)
    if ingrediente is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ingrediente no encontrado")
    return ingrediente


@router.post("/", response_model=IngredienteRead, status_code=status.HTTP_201_CREATED)
def create(
    data: IngredienteCreate,
    service: IngredienteService = Depends(get_service),
):
    return service.create(data)


@router.patch("/{ingrediente_id}", response_model=IngredienteRead)
def update(
    ingrediente_id: int,
    data: IngredienteUpdate,
    service: IngredienteService = Depends(get_service),
):
    ingrediente = service.update(ingrediente_id, data)
    if ingrediente is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ingrediente no encontrado")
    return ingrediente


@router.delete("/{ingrediente_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(
    ingrediente_id: int,
    service: IngredienteService = Depends(get_service),
):
    eliminado = service.delete(ingrediente_id)
    if not eliminado:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ingrediente no encontrado")
