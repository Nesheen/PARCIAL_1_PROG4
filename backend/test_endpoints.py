"""
Prueba todos los endpoints HTTP contra el servidor corriendo en localhost:8000.
Crea datos de prueba, los verifica, y los borra al final.
Requiere que el servidor esté corriendo: uvicorn app.main:app --reload
"""
import sys
import time
import requests

BASE = "http://localhost:8000"
OK   = "\033[92m✓\033[0m"
FAIL = "\033[91m✗\033[0m"

# Sufijo único para evitar colisiones de unique constraint entre corridas
TS = str(int(time.time()))[-5:]

errores = []

def check(condicion, msg):
    if condicion:
        print(f"  {OK}  {msg}")
    else:
        print(f"  {FAIL}  {msg}")
        errores.append(msg)

def safe_json(r):
    try:
        return r.json()
    except Exception:
        return {}

def post(path, body):
    return requests.post(f"{BASE}{path}", json=body)

def get(path):
    return requests.get(f"{BASE}{path}")

def patch(path, body):
    return requests.patch(f"{BASE}{path}", json=body)

def delete(path):
    return requests.delete(f"{BASE}{path}")


# ─────────── CATEGORIAS ───────────
print("\n--- CATEGORIAS ---")
cat_nombre = f"Cat_Test_{TS}"
cat_nombre_editado = f"Cat_Test_{TS}_Edit"

r = post("/categorias/", {"nombre": cat_nombre, "descripcion": "desc"})
check(r.status_code == 201, f"POST /categorias → 201 (got {r.status_code})")
cat_id = safe_json(r).get("id")

if cat_id:
    r = get(f"/categorias/{cat_id}")
    check(r.status_code == 200, f"GET /categorias/{cat_id} → 200")
    check(safe_json(r).get("nombre") == cat_nombre, "nombre correcto")

    r = patch(f"/categorias/{cat_id}", {"nombre": cat_nombre_editado})
    check(r.status_code == 200, f"PATCH /categorias/{cat_id} → 200 (got {r.status_code})")
    check(safe_json(r).get("nombre") == cat_nombre_editado, "nombre actualizado")

    r = get(f"/categorias/?nombre=Edit")
    check(r.status_code == 200 and any(c["id"] == cat_id for c in safe_json(r)),
          "GET /categorias/?nombre=Edit → filtra correctamente")

    r = get("/categorias/99999")
    check(r.status_code == 404, "GET /categorias/99999 → 404")


# ─────────── INGREDIENTES ───────────
print("\n--- INGREDIENTES ---")
ing_nombre = f"Ing_Test_{TS}"

r = post("/ingredientes/", {"nombre": ing_nombre, "es_alergeno": True})
check(r.status_code == 201, f"POST /ingredientes → 201 (got {r.status_code})")
ing_id = safe_json(r).get("id")

if ing_id:
    r = get(f"/ingredientes/{ing_id}")
    check(r.status_code == 200, f"GET /ingredientes/{ing_id} → 200")

    r = patch(f"/ingredientes/{ing_id}", {"descripcion": "desc actualizada"})
    check(r.status_code == 200, f"PATCH /ingredientes/{ing_id} → 200 (got {r.status_code})")

    r = get("/ingredientes/?es_alergeno=true")
    check(r.status_code == 200 and any(i["id"] == ing_id for i in safe_json(r)),
          "GET /ingredientes/?es_alergeno=true → filtra correctamente")

    r = get("/ingredientes/99999")
    check(r.status_code == 404, "GET /ingredientes/99999 → 404")


# ─────────── PRODUCTOS ───────────
print("\n--- PRODUCTOS ---")
prod_nombre = f"Prod_Test_{TS}"

r = post("/productos/", {"nombre": prod_nombre, "precio_base": 100.0, "stock_cantidad": 5})
check(r.status_code == 201, f"POST /productos → 201 (got {r.status_code})")
prod_id = safe_json(r).get("id")

if prod_id:
    r = get(f"/productos/{prod_id}")
    check(r.status_code == 200, f"GET /productos/{prod_id} → 200")
    check(safe_json(r).get("categorias") == [], "categorias inicialmente vacías")
    check(safe_json(r).get("ingredientes") == [], "ingredientes inicialmente vacíos")

    r = patch(f"/productos/{prod_id}", {"precio_base": 150.0})
    check(r.status_code == 200 and safe_json(r).get("precio_base") == 150.0,
          f"PATCH /productos/{prod_id} → precio actualizado (got {r.status_code})")

    r = get("/productos/?disponible=true")
    check(r.status_code == 200 and any(p["id"] == prod_id for p in safe_json(r)),
          "GET /productos/?disponible=true → filtra correctamente")

    r = get("/productos/99999")
    check(r.status_code == 404, "GET /productos/99999 → 404")


# ─────────── RELACIONES N:N ───────────
print("\n--- RELACIONES N:N ---")

if prod_id and cat_id:
    r = post(f"/productos/{prod_id}/categorias/{cat_id}", None)
    check(r.status_code == 200, f"POST .../categorias/{cat_id} → 200 (got {r.status_code})")

    r = post(f"/productos/{prod_id}/categorias/{cat_id}", None)
    check(r.status_code == 404, "POST duplicado → 404 (no duplica)")

    r = get(f"/productos/{prod_id}")
    ids_cat = [c["id"] for c in safe_json(r).get("categorias", [])]
    check(cat_id in ids_cat, f"producto.categorias contiene id={cat_id}")

if prod_id and ing_id:
    r = post(f"/productos/{prod_id}/ingredientes/{ing_id}", None)
    check(r.status_code == 200, f"POST .../ingredientes/{ing_id} → 200 (got {r.status_code})")

    r = get(f"/productos/{prod_id}")
    ids_ing = [i["id"] for i in safe_json(r).get("ingredientes", [])]
    check(ing_id in ids_ing, f"producto.ingredientes contiene id={ing_id}")

    r = delete(f"/productos/{prod_id}/ingredientes/{ing_id}")
    check(r.status_code == 204, f"DELETE .../ingredientes/{ing_id} → 204")

if prod_id and cat_id:
    r = delete(f"/productos/{prod_id}/categorias/{cat_id}")
    check(r.status_code == 204, f"DELETE .../categorias/{cat_id} → 204")


# ─────────── LIMPIEZA ───────────
print("\n--- LIMPIEZA ---")

if prod_id:
    r = delete(f"/productos/{prod_id}")
    check(r.status_code == 204, f"DELETE /productos/{prod_id} → 204")
    r = get(f"/productos/{prod_id}")
    check(r.status_code == 404, "GET después de delete → 404 (soft delete OK)")

if ing_id:
    r = delete(f"/ingredientes/{ing_id}")
    check(r.status_code == 204, f"DELETE /ingredientes/{ing_id} → 204")

if cat_id:
    r = delete(f"/categorias/{cat_id}")
    check(r.status_code == 204, f"DELETE /categorias/{cat_id} → 204")


# ─────────── RESUMEN ───────────
print()
if not errores:
    print("✅ Todos los endpoints funcionan correctamente.\n")
else:
    print(f"❌ {len(errores)} error(es) encontrado(s):")
    for e in errores:
        print(f"   - {e}")
    sys.exit(1)
