
from datetime import date
from typing import Literal

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from pydantic import BaseModel, Field


app = FastAPI(
    title="Sistema de gestión de tableros y tareas",
    description="Proyecto Integrador DAB-2201",
    version="0.1.0"
)


# MODELOS

class TableroCreate(BaseModel):
    nombre: str = Field(min_length=3, max_length=50)
    descripcion: str | None = Field(default=None, max_length=200)


class TareaCreate(BaseModel):
    titulo: str = Field(min_length=3, max_length=100)
    estado: Literal["pendiente", "en_progreso", "hecha"] = "pendiente"
    prioridad: Literal["baja", "media", "alta"] = "media"
    fecha_limite: date | None = None


# ALMACENAMIENTO EN MEMORIA

tableros = {}
tareas = {}

siguiente_tablero_id = 1
siguiente_tarea_id = 1

USUARIO_ID = 1


# MANEJO DE ERRORES

@app.exception_handler(RequestValidationError)
async def error_validacion(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "error": {
                "codigo": "DATOS_INVALIDOS",
                "mensaje": "Los datos enviados no cumplen las validaciones."
            }
        }
    )


@app.exception_handler(StarletteHTTPException)
async def error_http(request: Request, exc: StarletteHTTPException):
    errores = {
        404: ("RECURSO_NO_ENCONTRADO", "El recurso solicitado no existe."),
        405: ("METODO_NO_PERMITIDO", "El método HTTP no está permitido.")
    }

    codigo, mensaje = errores.get(
        exc.status_code,
        ("ERROR_HTTP", str(exc.detail))
    )

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "codigo": codigo,
                "mensaje": mensaje
            }
        }
    )


# ENDPOINTS GENERALES

@app.get("/health")
def health():
    return {"status": "ok"}


# TABLEROS

@app.get("/api/tableros")
def listar_tableros():
    return {"tableros": list(tableros.values())}


@app.post("/api/tableros", status_code=201)
def crear_tablero(datos: TableroCreate):
    global siguiente_tablero_id

    tablero = {
        "id": siguiente_tablero_id,
        "nombre": datos.nombre,
        "descripcion": datos.descripcion,
        "usuario_id": USUARIO_ID
    }

    tableros[siguiente_tablero_id] = tablero
    siguiente_tablero_id += 1

    return tablero


# TAREAS

@app.get("/api/tableros/{tablero_id}/tareas")
def listar_tareas(tablero_id: int):
    if tablero_id not in tableros:
        raise HTTPException(status_code=404)

    resultado = [
        tarea for tarea in tareas.values()
        if tarea["tablero_id"] == tablero_id
    ]

    return {"tareas": resultado}


@app.post("/api/tableros/{tablero_id}/tareas", status_code=201)
def crear_tarea(tablero_id: int, datos: TareaCreate):
    global siguiente_tarea_id

    if tablero_id not in tableros:
        raise HTTPException(status_code=404)

    tarea = {
        "id": siguiente_tarea_id,
        "tablero_id": tablero_id,
        "titulo": datos.titulo,
        "estado": datos.estado,
        "prioridad": datos.prioridad,
        "fecha_limite": (
            datos.fecha_limite.isoformat()
            if datos.fecha_limite else None
        )
    }

    tareas[siguiente_tarea_id] = tarea
    siguiente_tarea_id += 1

    return tarea


@app.get("/api/tareas/{tarea_id}")
def obtener_tarea(tarea_id: int):
    if tarea_id not in tareas:
        raise HTTPException(status_code=404)

    return tareas[tarea_id]


@app.delete("/api/tareas/{tarea_id}", status_code=204)
def eliminar_tarea(tarea_id: int):
    if tarea_id not in tareas:
        raise HTTPException(status_code=404)

    del tareas[tarea_id]
    return None
