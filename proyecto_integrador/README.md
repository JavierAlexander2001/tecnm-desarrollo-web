
# Proyecto Integrador: Sistema de Gestión de Tableros y Tareas

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Equipo:** Javier Alexander Aviles Darza y Leizi Asrtril Poot Cabrera  
**Dominio:** Tablero → Tarea  
**Docente:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Repositorio:** https://github.com/JavierAlexander2001/tecnm-desarrollo-web

## 1. Descripción del proyecto

El proyecto consiste en desarrollar un sistema para organizar tableros y administrar tareas dentro de ellos. Permite crear tableros, agregar tareas, consultar su información y eliminar tareas.

El sistema se desarrollará en cuatro hitos, agregando nuevas funciones progresivamente.

## 2. Alcance del Hito 1

En este primer hito se desarrolló una API REST que permite:

- Crear y consultar tableros.
- Crear tareas dentro de un tablero.
- Consultar tareas individuales.
- Listar las tareas de un tablero.
- Eliminar tareas.
- Validar los datos recibidos.
- Mostrar errores con respuestas uniformes.

La API utiliza un usuario fijo con `usuario_id = 1`.

Todavía no incluye autenticación real, roles, base de datos ni frontend funcional.

## 3. Tecnologías utilizadas

- Python 3
- FastAPI
- Pydantic v2
- Uvicorn
- Pytest
- HTTPX

El almacenamiento de información se realiza en memoria mediante diccionarios.

## 4. Estructura del proyecto

```text
proyecto_integrador/
├── src/
│   ├── __init__.py
│   └── main.py
├── tests/
│   └── test_hito1.py
├── docs/
│   ├── decisiones.md
│   └── hito-1.md
├── frontend/
├── migrations/
├── GUIA.md
└── README.md
```

## 5. Instalación y ejecución

### Instalar dependencias

```bash
pip install fastapi uvicorn "pydantic>=2,<3" pytest httpx
```

### Iniciar el servidor

Desde la carpeta `proyecto_integrador`, ejecutar:

```bash
uvicorn src.main:app --reload --port 8000
```

### Consultar la documentación

Abrir en el navegador:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/openapi.json
- http://127.0.0.1:8000/health

## 6. Endpoints del Hito 1

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/health` | Comprueba el estado de la API |
| GET | `/api/tableros` | Lista los tableros |
| POST | `/api/tableros` | Crea un tablero |
| GET | `/api/tableros/{tablero_id}/tareas` | Lista las tareas de un tablero |
| POST | `/api/tableros/{tablero_id}/tareas` | Crea una tarea |
| GET | `/api/tareas/{tarea_id}` | Consulta una tarea |
| DELETE | `/api/tareas/{tarea_id}` | Elimina una tarea |

### Códigos de respuesta

- `200`: operación realizada correctamente.
- `201`: registro creado.
- `204`: tarea eliminada.
- `404`: recurso no encontrado.
- `405`: método no permitido.
- `422`: datos inválidos.

## 7. Ejecutar las pruebas

Desde la carpeta `proyecto_integrador`, ejecutar:

```bash
PYTHONPATH=. pytest -v tests/test_hito1.py
```

Las pruebas comprueban la creación, consulta, validación y eliminación de tableros y tareas.

**Resultado obtenido durante el desarrollo:** 8 pruebas aprobadas.

## 8. Hitos del proyecto

| Hito | Descripción | Etiqueta |
|---|---|---|
| 1 | Contrato y API en memoria | `v0.1-hito1` |
| 2 | Capas y seguridad | `v0.2-hito2` |
| 3 | Persistencia y OWASP | `v0.3-hito3` |
| 4 | Producto final | `v1.0-final` |

## 9. Documentación

- `docs/decisiones.md`: decisiones de diseño del proyecto.
- `docs/hito-1.md`: requisitos y resultados del primer hito.
- `GUIA.md`: guía general del proyecto.

## 10. Trabajo en equipo

El proyecto es desarrollado por:

- Javier Alexander Aviles Darza.
- Leizi Asrtril Poot Cabrera.

## 11. Uso de inteligencia artificial

Se utilizó inteligencia artificial como apoyo para desarrollar, revisar y corregir partes del código. Las decisiones y modificaciones deben ser comprendidas por los integrantes del equipo y documentadas durante el proyecto.
