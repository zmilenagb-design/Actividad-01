from fastapi import FastAPI
from typing import Union

# Crear instancia de la aplicación FastAPI
app = FastAPI(
    title="API Usuarios - FastAPI",
    description="API minimalista construida con FastAPI y Python",
    version="1.0.0"
)

# ────────────────────────────────────────────
# ENDPOINT 1: GET /
# Valida que el servidor está en funcionamiento
# ────────────────────────────────────────────
@app.get("/")
def read_root():
    return {"Hello": "World"}


# ────────────────────────────────────────────
# ENDPOINT 2: GET /items/{item_id}
# Manejo de parámetros de ruta y parámetros opcionales (query params)
# Prueba: http://127.0.0.1:8000/items/9?q=Smart%20TV%2080
# ────────────────────────────────────────────
@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}