
from typing import Literal
from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field


# Configuración de la API
app = FastAPI(
    title="Sistema de Gestión de Tableros y Tareas",
    version="0.1.0",
    description="API para administrar tableros y sus tareas."
)


# Modelos de entrada
class TableroCrear(BaseModel):
    nombre: str = Field(min_length=3, max_length=50)
    descripcion: str | None = Field(default=None, max_length=200)


class TareaCrear(BaseModel):
    titulo: str = Field(min_length=3, max_length=100)
    descripcion: str | None = Field(default=None, max_length=300)
    estado: Literal["pendiente", "en_progreso", "hecha"] = "pendiente"


# Modelos de respuesta
class Tablero(BaseModel):
    id: int
    nombre: str
    descripcion: str | None
    usuario_id: int


class Tarea(BaseModel):
    id: int
    tablero_id: int
    titulo: str
    descripcion: str | None
    estado: Literal["pendiente", "en_progreso", "hecha"]


# Almacenamiento temporal en memoria
tableros = {}
tareas = {}

siguiente_tablero_id = 1
siguiente_tarea_id = 1

USUARIO_ID = 1


# Formato uniforme para errores de validación
@app.exception_handler(RequestValidationError)
async def error_validacion(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "error": {
                "codigo": "ERROR_VALIDACION",
                "mensaje": "Los datos enviados no son válidos."
            }
        }
    )


# Formato uniforme para errores HTTP
@app.exception_handler(HTTPException)
async def error_http(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        headers=exc.headers,
        content={
            "error": {
                "codigo": "ERROR_HTTP",
                "mensaje": str(exc.detail)
            }
        }
    )


# Comprobar que la API funciona
@app.get("/health")
def health():
    return {"estado": "activo"}


# Listar tableros
@app.get("/api/tableros", response_model=list[Tablero])
def listar_tableros():
    return list(tableros.values())


# Crear tablero
@app.post("/api/tableros", response_model=Tablero, status_code=201)
def crear_tablero(datos: TableroCrear):
    global siguiente_tablero_id

    nuevo_tablero = Tablero(
        id=siguiente_tablero_id,
        nombre=datos.nombre,
        descripcion=datos.descripcion,
        usuario_id=USUARIO_ID
    )

    tableros[siguiente_tablero_id] = nuevo_tablero
    siguiente_tablero_id += 1

    return nuevo_tablero


# Listar tareas de un tablero
@app.get("/api/tableros/{tablero_id}/tareas", response_model=list[Tarea])
def listar_tareas(tablero_id: int):
    if tablero_id not in tableros:
        raise HTTPException(status_code=404, detail="Tablero no encontrado")

    return [
        tarea for tarea in tareas.values()
        if tarea.tablero_id == tablero_id
    ]


# Crear tarea dentro de un tablero
@app.post(
    "/api/tableros/{tablero_id}/tareas",
    response_model=Tarea,
    status_code=201
)
def crear_tarea(tablero_id: int, datos: TareaCrear):
    global siguiente_tarea_id

    if tablero_id not in tableros:
        raise HTTPException(status_code=404, detail="Tablero no encontrado")

    nueva_tarea = Tarea(
        id=siguiente_tarea_id,
        tablero_id=tablero_id,
        titulo=datos.titulo,
        descripcion=datos.descripcion,
        estado=datos.estado
    )

    tareas[siguiente_tarea_id] = nueva_tarea
    siguiente_tarea_id += 1

    return nueva_tarea


# Consultar una tarea
@app.get("/api/tareas/{tarea_id}", response_model=Tarea)
def consultar_tarea(tarea_id: int):
    if tarea_id not in tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    return tareas[tarea_id]


# Eliminar una tarea
@app.delete("/api/tareas/{tarea_id}", status_code=204)
def eliminar_tarea(tarea_id: int):
    if tarea_id not in tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    del tareas[tarea_id]

    return Response(status_code=204)
