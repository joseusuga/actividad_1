from typing import Dict, List, Optional

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import uvicorn


# -----------------------------
# Modelos (Pydantic)
# -----------------------------
class TareaBase(BaseModel):
    """
    Datos base de una tarea.
    """
    titulo: str = Field(..., min_length=1, max_length=120, description="Título de la tarea")
    descripcion: Optional[str] = Field("", max_length=1000, description="Descripción opcional")


class TareaCreate(TareaBase):
    """
    Datos necesarios para crear una tarea.
    """
    pass


class TareaUpdate(BaseModel):
    """
    Datos para actualizar una tarea (parcial o total).
    """
    titulo: Optional[str] = Field(None, min_length=1, max_length=120)
    descripcion: Optional[str] = Field(None, max_length=1000)


class Tarea(TareaBase):
    """
    Representación completa de una tarea.
    """
    id: int = Field(..., ge=1, description="Identificador autoincremental")


# -----------------------------
# App FastAPI y CORS (opcional)
# -----------------------------
app = FastAPI(
    title="Agenda de Tareas",
    description="API CRUD en memoria para gestionar tareas: listar, crear, leer por ID, actualizar y eliminar.",
    version="1.0.0",
)

# Habilitar CORS para pruebas locales (opcional)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# Almacenamiento en memoria
# -----------------------------
tareas_db: Dict[int, Tarea] = {}
siguiente_id: int = 1


# -----------------------------
# Endpoints
# -----------------------------
@app.get("/", tags=["root"])
def root():
    """
    Endpoint raíz con mensaje de bienvenida.
    """
    return {"mensaje": "Bienvenido a la Agenda de Tareas API", "documentacion": "/docs"}


@app.get("/tareas", response_model=List[Tarea], tags=["tareas"])
def listar_tareas():
    """
    Listar todas las tareas.
    """
    return list(tareas_db.values())


@app.get("/tareas/{tarea_id}", response_model=Tarea, tags=["tareas"])
def obtener_tarea(tarea_id: int):
    """
    Obtener una tarea por su ID.
    """
    tarea = tareas_db.get(tarea_id)
    if not tarea:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Tarea con ID {tarea_id} no encontrada",
        )
    return tarea


@app.post("/tareas", response_model=Tarea, status_code=status.HTTP_201_CREATED, tags=["tareas"])
def crear_tarea(nueva: TareaCreate):
    """
    Crear una tarea y devolverla con su ID asignado.
    """
    global siguiente_id
    tarea = Tarea(id=siguiente_id, **nueva.model_dump())
    tareas_db[siguiente_id] = tarea
    siguiente_id += 1
    return tarea


@app.put("/tareas/{tarea_id}", response_model=Tarea, tags=["tareas"])
def actualizar_tarea(tarea_id: int, cambios: TareaUpdate):
    """
    Actualiza parcial o totalmente una tarea existente.
    """
    existente = tareas_db.get(tarea_id)
    if not existente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Tarea con ID {tarea_id} no encontrada",
        )
    # Actualización parcial usando Pydantic
    actualizado = existente.model_copy(update=cambios.model_dump(exclude_unset=True))
    tareas_db[tarea_id] = actualizado
    return actualizado


@app.delete("/tareas/{tarea_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["tareas"])
def eliminar_tarea(tarea_id: int):
    """
    Eliminar una tarea por su ID.
    """
    if tarea_id not in tareas_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Tarea con ID {tarea_id} no encontrada",
        )
    del tareas_db[tarea_id]
    # 204 No Content: no retornamos cuerpo
    return None


# -----------------------------
# Ejecutar servidor (opcional)
# -----------------------------
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
