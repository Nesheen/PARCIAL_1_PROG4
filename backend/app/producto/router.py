from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Query, status
from app.producto.schema import ProductoCreate, ProductoRead, ProductoUpdate
from app.producto.service import ProductoService
from app.core.unit_of_work import UnitOfWork

router = APIRouter(prefix="/productos", tags=["Productos"])


def get_service() -> ProductoService:
    return ProductoService(UnitOfWork())


@router.get("/", response_model=list[ProductoRead])
def get_all(
    disponible: Annotated[bool | None, Query(description="Filtrar por disponibilidad")] = None,
    service: ProductoService = Depends(get_service),
):
    productos = service.get_all()
    if disponible is not None:
        productos = [p for p in productos if p.disponible == disponible]
    return productos


@router.get("/{producto_id}", response_model=ProductoRead)
def get_by_id(
    producto_id: int,
    service: ProductoService = Depends(get_service),
):
    producto = service.get_by_id(producto_id)
    if producto is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
    return producto


@router.post("/", response_model=ProductoRead, status_code=status.HTTP_201_CREATED)
def create(
    data: ProductoCreate,
    service: ProductoService = Depends(get_service),
):
    return service.create(data)


@router.patch("/{producto_id}", response_model=ProductoRead)
def update(
    producto_id: int,
    data: ProductoUpdate,
    service: ProductoService = Depends(get_service),
):
    producto = service.update(producto_id, data)
    if producto is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
    return producto


@router.delete("/{producto_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(
    producto_id: int,
    service: ProductoService = Depends(get_service),
):
    eliminado = service.delete(producto_id)
    if not eliminado:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")


# --- Relaciones N:N con Categorías ---

@router.post("/{producto_id}/categorias/{categoria_id}", status_code=status.HTTP_200_OK)
def agregar_categoria(
    producto_id: int,
    categoria_id: int,
    es_principal: Annotated[bool, Query(description="Marcar como categoría principal")] = False,
    service: ProductoService = Depends(get_service),
):
    ok = service.agregar_categoria(producto_id, categoria_id, es_principal)
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Producto o categoría no encontrados, o la relación ya existe",
        )
    return {"mensaje": "Categoría agregada al producto"}


@router.delete("/{producto_id}/categorias/{categoria_id}", status_code=status.HTTP_204_NO_CONTENT)
def quitar_categoria(
    producto_id: int,
    categoria_id: int,
    service: ProductoService = Depends(get_service),
):
    ok = service.quitar_categoria(producto_id, categoria_id)
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Relación entre producto y categoría no encontrada",
        )


# --- Relaciones N:N con Ingredientes ---

@router.post("/{producto_id}/ingredientes/{ingrediente_id}", status_code=status.HTTP_200_OK)
def agregar_ingrediente(
    producto_id: int,
    ingrediente_id: int,
    es_removible: Annotated[bool, Query(description="Indica si el cliente puede pedir que se quite")] = False,
    service: ProductoService = Depends(get_service),
):
    ok = service.agregar_ingrediente(producto_id, ingrediente_id, es_removible)
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Producto o ingrediente no encontrados, o la relación ya existe",
        )
    return {"mensaje": "Ingrediente agregado al producto"}


@router.delete("/{producto_id}/ingredientes/{ingrediente_id}", status_code=status.HTTP_204_NO_CONTENT)
def quitar_ingrediente(
    producto_id: int,
    ingrediente_id: int,
    service: ProductoService = Depends(get_service),
):
    ok = service.quitar_ingrediente(producto_id, ingrediente_id)
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Relación entre producto e ingrediente no encontrada",
        )
