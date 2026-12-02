# Decisiones del proyecto

**Equipo:** [Nombre 1] y [Nombre 2]  
**Dominio:** [Tablero → Tarea | Espacio → Reserva | Categoría → Gasto]

> Una página por hito. No es un diario: es el registro de las decisiones que explican **por qué** el proyecto es como es.

---

## Hito 1 · Contrato y mock

**Fecha:** [DD/MM/AAAA]  
**Tag:** `v0.1-hito1`

- **Qué construí:** [ Desarrollé una API REST con FastAPI para administrar tableros y tareas. Implementé la creación, consulta y eliminación de tareas, además de la consulta y creación de tableros. También agregué validaciones y documentación OpenAPI.]
- **Decisión de diseño:** [Utilicé modelos de Pydantic para validar los datos de entrada y almacenamiento en memoria mediante diccionarios. Cada tarea está relacionada con un tablero mediante su identificador.]
- **Alternativa descartada:** [ No utilicé una base de datos desde el inicio, porque el objetivo del primer hito es trabajar con una API simulada y almacenamiento en memoria.]
- **Trade-off aceptado:** [Los datos se pierden cuando se reinicia la aplicación, pero el almacenamiento en memoria permite desarrollar y probar los endpoints sin configurar una base de datos.]
- **Qué falta para el Hito 2:** [Organizar el código en capas, implementar autenticación con JWT, manejar roles de usuario y proteger las rutas de la API.]

---

## Hito 2 · Capas y seguridad

**Fecha:** [DD/MM/AAAA]  
**Tag:** `v0.2-hito2`

- **Qué construí:** [resumen]
- **Decisión de diseño:** [por ejemplo, inyectar el repositorio con Depends]
- **Alternativa descartada:** [ ]
- **Trade-off aceptado:** [ ]
- **Qué falta para el Hito 3:** [ ]

---

## Hito 3 · Persistencia y OWASP

**Fecha:** [DD/MM/AAAA]  
**Tag:** `v0.3-hito3`

- **Qué construí:** [resumen]
- **Decisión de diseño:** [esquema, transacción, migración]
- **Alternativa descartada:** [ ]
- **Trade-off aceptado:** [ ]
- **Qué falta para el Hito 4:** [ ]

---

## Hito 4 · Producto

**Fecha:** [DD/MM/AAAA]  
**Tag:** `v1.0-final`

- **Qué construí:** [resumen]
- **Decisión de diseño:** [SPA, Dockerfile, demo]
- **Alternativa descartada:** [ ]
- **Trade-off aceptado:** [ ]
- **Qué haría con una semana más:** [sin implementarlo]

---

## Uso de IA

| Hito | Consulta | Qué acepté | Qué corregí |
| :--- | :--- | :--- | :--- |
| 1 | [

Apoyo para desarrollar y comprobar la API REST.] | [Orientación sobre FastAPI, validaciones y pruebas con Pytest.] | [Adapté los ejemplos al dominio Tablero → Tarea y corregí las rutas de los archivos de pruebas.] |
| 2 | [ ] | [ ] | [ ] |
| 3 | [ ] | [ ] | [ ] |
| 4 | [ ] | [ ] | [ ] |
