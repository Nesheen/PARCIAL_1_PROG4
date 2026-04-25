"""
Script para testear los services de categoria, ingrediente y producto
directamente contra la base de datos, sin levantar el servidor HTTP.
"""
import sys
from dotenv import load_dotenv
load_dotenv(override=True)

from app.core.database import create_db_and_tables, get_session
from app.categoria.schema import CategoriaCreate
from app.ingrediente.schema import IngredienteCreate
from app.producto.schema import ProductoCreate
from app.categoria import service as cat_svc
from app.ingrediente import service as ing_svc
from app.producto import service as prod_svc

# Importamos los modelos para que SQLModel los registre antes del create_all
from app.core import links  # noqa: F401
from app.categoria import model as _  # noqa: F401
from app.ingrediente import model as __  # noqa: F401
from app.producto import model as ___  # noqa: F401

def ok(msg): print(f"  ✓ {msg}")
def fail(msg): print(f"  ✗ {msg}"); sys.exit(1)

create_db_and_tables()
session = next(get_session())

print("\n--- TEST: Categoria ---")
cat = cat_svc.create(session, CategoriaCreate(nombre="Bebidas_test", descripcion="Test"))
ok(f"create → id={cat.id}, nombre={cat.nombre}")

cats = cat_svc.get_all(session)
if any(c.id == cat.id for c in cats): ok("get_all → aparece en la lista")
else: fail("get_all → NO aparece")

cat_by_id = cat_svc.get_by_id(session, cat.id)
if cat_by_id: ok(f"get_by_id → encontrado")
else: fail("get_by_id → None inesperado")

print("\n--- TEST: Ingrediente ---")
ing = ing_svc.create(session, IngredienteCreate(nombre="Azucar_test", es_alergeno=False))
ok(f"create → id={ing.id}, nombre={ing.nombre}")

ing_by_id = ing_svc.get_by_id(session, ing.id)
if ing_by_id: ok("get_by_id → encontrado")
else: fail("get_by_id → None inesperado")

print("\n--- TEST: Producto ---")
prod = prod_svc.create(session, ProductoCreate(
    nombre="Cafe_test", precio_base=150.0, stock_cantidad=10
))
ok(f"create → id={prod.id}, nombre={prod.nombre}")

prod_by_id = prod_svc.get_by_id(session, prod.id)
if prod_by_id: ok("get_by_id → encontrado")
else: fail("get_by_id → None inesperado")

print("\n--- TEST: Relaciones N:N ---")
resultado = prod_svc.agregar_categoria(session, prod.id, cat.id, es_principal=True)
if resultado: ok(f"agregar_categoria → True")
else: fail("agregar_categoria → False inesperado")

resultado = prod_svc.agregar_ingrediente(session, prod.id, ing.id, es_removible=True)
if resultado: ok(f"agregar_ingrediente → True")
else: fail("agregar_ingrediente → False inesperado")

# Leemos el producto fresco y verificamos las listas
session.expire(prod)  # forzamos que SQLModel recargue las relaciones
prod_fresco = prod_svc.get_by_id(session, prod.id)
cat_ids = [c.id for c in prod_fresco.categorias]
ing_ids = [i.id for i in prod_fresco.ingredientes]
if cat.id in cat_ids: ok(f"producto.categorias → contiene id={cat.id}")
else: fail(f"producto.categorias → NO contiene id={cat.id}, tiene: {cat_ids}")
if ing.id in ing_ids: ok(f"producto.ingredientes → contiene id={ing.id}")
else: fail(f"producto.ingredientes → NO contiene id={ing.id}, tiene: {ing_ids}")

# Duplicado: debe devolver False
resultado = prod_svc.agregar_categoria(session, prod.id, cat.id)
if not resultado: ok("agregar_categoria duplicado → False (correcto, no duplica)")
else: fail("agregar_categoria duplicado → True inesperado")

resultado = prod_svc.quitar_categoria(session, prod.id, cat.id)
if resultado: ok("quitar_categoria → True")
else: fail("quitar_categoria → False inesperado")

print("\n--- TEST: Soft Delete ---")
deleted = prod_svc.delete(session, prod.id)
if deleted: ok("delete → True")
else: fail("delete → False inesperado")

prod_eliminado = prod_svc.get_by_id(session, prod.id)
if prod_eliminado is None: ok("get_by_id después de delete → None (soft delete OK)")
else: fail("get_by_id después de delete → devolvió el producto, soft delete no funcionó")

# Limpieza: borramos los registros de prueba para no ensuciar la DB
cat_svc.delete(session, cat.id)
ing_svc.delete(session, ing.id)
ok("limpieza de datos de prueba → OK")

print("\n✅ Todos los tests pasaron.\n")
