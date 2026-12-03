import pytest
from fastapi.testclient import TestClient
import src.main as main

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def limpiar_datos():
    main.tableros.clear()
    main.tareas.clear()
    main.siguiente_tablero_id = 1
    main.siguiente_tarea_id = 1


def crear_tablero():
    return client.post(
        "/api/tableros",
        json={"nombre": "Mi tablero"}
    )


def crear_tarea():
    crear_tablero()
    return client.post(
        "/api/tableros/1/tareas",
        json={"titulo": "Primera tarea"}
    )


def test_01_crear_tablero():
    respuesta = crear_tablero()

    assert respuesta.status_code == 201
    assert respuesta.json()["id"] == 1


def test_02_crear_tablero_invalido():
    respuesta = client.post(
        "/api/tableros",
        json={"nombre": "AB"}
    )

    assert respuesta.status_code == 422
    assert respuesta.json()["error"]["codigo"] == "ERROR_VALIDACION"


def test_03_listar_tableros():
    crear_tablero()

    respuesta = client.get("/api/tableros")

    assert respuesta.status_code == 200
    assert len(respuesta.json()) == 1


def test_04_crear_tarea():
    respuesta = crear_tarea()

    assert respuesta.status_code == 201
    assert respuesta.json()["tablero_id"] == 1


def test_05_crear_tarea_en_tablero_inexistente():
    respuesta = client.post(
        "/api/tableros/999/tareas",
        json={"titulo": "Tarea de prueba"}
    )

    assert respuesta.status_code == 404


def test_06_listar_tareas():
    crear_tarea()

    respuesta = client.get("/api/tableros/1/tareas")

    assert respuesta.status_code == 200
    assert len(respuesta.json()) == 1


def test_07_eliminar_tarea():
    crear_tarea()

    respuesta = client.delete("/api/tareas/1")
    consulta = client.get("/api/tareas/1")

    assert respuesta.status_code == 204
    assert consulta.status_code == 404


def test_08_metodo_no_permitido():
    respuesta = client.patch("/api/tableros")

    assert respuesta.status_code == 405
