
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from main import app, tableros, tareas
import main


client = TestClient(app)


@pytest.fixture(autouse=True)
def limpiar_datos():
    tableros.clear()
    tareas.clear()
    main.siguiente_tablero_id = 1
    main.siguiente_tarea_id = 1


def crear_tablero():
    return client.post(
        "/api/tableros",
        json={"nombre": "Mi tablero"}
    )


def test_01_crear_principal_valido():
    respuesta = crear_tablero()

    assert respuesta.status_code == 201
    assert respuesta.json()["id"] == 1


def test_02_crear_principal_invalido():
    respuesta = client.post("/api/tableros", json={})

    assert respuesta.status_code == 422
    assert "error" in respuesta.json()


def test_03_listar_principales():
    crear_tablero()

    respuesta = client.get("/api/tableros")

    assert respuesta.status_code == 200
    assert len(respuesta.json()["tableros"]) == 1


def test_04_crear_hijo_valido():
    crear_tablero()

    respuesta = client.post(
        "/api/tableros/1/tareas",
        json={"titulo": "Primera tarea"}
    )

    assert respuesta.status_code == 201
    assert respuesta.json()["tablero_id"] == 1


def test_05_crear_hijo_en_padre_inexistente():
    respuesta = client.post(
        "/api/tableros/999/tareas",
        json={"titulo": "Tarea de prueba"}
    )

    assert respuesta.status_code == 404


def test_06_listar_hijos_del_padre():
    crear_tablero()

    client.post(
        "/api/tableros/1/tareas",
        json={"titulo": "Primera tarea"}
    )

    respuesta = client.get("/api/tableros/1/tareas")

    assert respuesta.status_code == 200
    assert len(respuesta.json()["tareas"]) == 1


def test_07_eliminar_hijo_y_consultarlo():
    crear_tablero()

    client.post(
        "/api/tableros/1/tareas",
        json={"titulo": "Primera tarea"}
    )

    eliminar = client.delete("/api/tareas/1")
    consultar = client.get("/api/tareas/1")

    assert eliminar.status_code == 204
    assert consultar.status_code == 404


def test_08_verbo_no_permitido():
    respuesta = client.patch("/api/tareas/1")

    assert respuesta.status_code == 405




==============================================================================
VERIFICACIÓN DEL RESULTADO · 11 casos · main.py
==============================================================================
✅ 01. Verificar estado de la API
✅ 02. Crear tablero válido
✅ 03. Rechazar tablero con datos inválidos
✅ 04. Listar tableros
✅ 05. Crear tarea válida
✅ 06. Rechazar tarea con tablero inexistente
✅ 07. Listar tareas del tablero
✅ 08. Eliminar tarea
✅ 09. Consultar tarea eliminada
✅ 10. Método HTTP no permitido
✅ 11. Contrato OpenAPI disponible
------------------------------------------------------------------------------
RESULTADO: 11/11 casos correctos. ¡Resultado logrado!
