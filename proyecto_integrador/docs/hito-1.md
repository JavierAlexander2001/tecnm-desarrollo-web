# Hito 1 · Contrato y mock API

**Sesión 10** · Peso: **7.5%** · Etiqueta: `v0.1-hito1`

> **Resultado:** una API en memoria con dos entidades relacionadas (Tablero → Tarea), contrato OpenAPI, validación y ocho pruebas HTTP aprobadas. Sin autenticación real ni base de datos todavía.

---

## 1. Qué debe existir al final

```text
GET  /docs                              -> Swagger
GET  /openapi.json                      -> contrato OpenAPI
GET  /health                            -> {"estado":"activo"}

GET  /api/tableros                      -> 200 lista de tableros
POST /api/tableros                      -> 201 crea un tablero
GET  /api/tableros/{tablero_id}/tareas  -> 200 lista de tareas
POST /api/tableros/{tablero_id}/tareas  -> 201 crea una tarea
GET  /api/tareas/{tarea_id}             -> 200 consulta una tarea
DELETE /api/tareas/{tarea_id}           -> 204 elimina una tarea
GET  /api/tareas/999                    -> 404 si no existe
POST /api/tableros {}                   -> 422 si los datos son inválidos
PATCH /api/tableros                     -> 405 método no permitido
