# Decisiones del proyecto

**Equipo:** Javier Alexander Aviles Darza y Leizi Asrtril Poot Cabrera  
**Dominio:** Tablero → Tarea

> Una página por hito. No es un diario: es el registro de las decisiones que explican por qué el proyecto es como es.

---

## Hito 1 · Contrato y mock

**Fecha:** 02/12/2026  
**Tag:** `v0.1-hito1`

- **Qué construí:** Desarrollé una API REST con FastAPI para administrar tableros y tareas. Implementé la creación y consulta de tableros, así como la creación, consulta, listado y eliminación de tareas. También agregué validaciones, manejo uniforme de errores y documentación OpenAPI.
- **Decisión de diseño:** Utilicé modelos de Pydantic para validar los datos y diccionarios para almacenar la información en memoria. Cada tarea está relacionada con un tablero mediante su identificador.
- **Alternativa descartada:** No utilicé una base de datos desde el inicio, porque el objetivo del primer hito es trabajar con una API y almacenamiento en memoria.
- **Trade-off aceptado:** Los datos se pierden cuando se reinicia la aplicación, pero el almacenamiento en memoria permite desarrollar y probar los endpoints sin configurar una base de datos.
- **Qué falta para el Hito 2:** Organizar el código en capas, implementar autenticación con JWT, manejar roles de usuario y proteger las rutas de la API.

---

## Hito 2 · Capas y seguridad

**Fecha:** [DD/MM/AAAA]  
**Tag:** `v0.2-hito2`

- **Qué construí:** [Pendiente]
- **Decisión de diseño:** [Pendiente]
- **Alternativa descartada:** [Pendiente]
- **Trade-off aceptado:** [Pendiente]
- **Qué falta para el Hito 3:** [Pendiente]

---

## Hito 3 · Persistencia y OWASP

**Fecha:** [DD/MM/AAAA]  
**Tag:** `v0.3-hito3`

- **Qué construí:** [Pendiente]
- **Decisión de diseño:** [Pendiente]
- **Alternativa descartada:** [Pendiente]
- **Trade-off aceptado:** [Pendiente]
- **Qué falta para el Hito 4:** [Pendiente]

---

## Hito 4 · Producto

**Fecha:** [DD/MM/AAAA]  
**Tag:** `v1.0-final`

- **Qué construí:** [Pendiente]
- **Decisión de diseño:** [Pendiente]
- **Alternativa descartada:** [Pendiente]
- **Trade-off aceptado:** [Pendiente]
- **Qué haría con una semana más:** [Pendiente]

---

## Uso de IA

| Hito | Consulta | Qué acepté | Qué corregí |
| :--- | :--- | :--- | :--- |
| 1 | Apoyo para desarrollar y revisar la API REST. | La estructura de endpoints, validaciones y manejo de errores. | Ajusté el código y las pruebas hasta obtener 8 resultados aprobados. |
| 2 | [Pendiente] | [Pendiente] | [Pendiente] |
| 3 | [Pendiente] | [Pendiente] | [Pendiente] |
| 4 | [Pendiente] | [Pendiente] | [Pendiente] |
