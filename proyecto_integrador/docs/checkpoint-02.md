# Checkpoint 02 · Cierre del Hito 2

**Equipo:** Javier Alexander Aviles Darza y Leszi Astril Cabrera Tuz  
**Dominio:** Tablero → Tarea  
**Sesión objetivo:** 25 · **Fecha de preparación:** 03/12/2026  
**Fecha oficial de entrega:** confirmar con el calendario del curso  
**Repositorio:** https://github.com/JavierAlexander2001/tecnm-desarrollo-web

> Preparado retrospectivamente desde el estado actual de `main`. El equipo debe completar fecha oficial, revisión, bloqueo y firmas antes de entregar.

## Hecho y evidencia

- Routers, servicios, repositorio y esquemas separados; registro/login con Argon2, JWT y roles; recursos protegidos por propietario.
- Suite actual de Hito 2: **10 pruebas aprobadas** dentro de `python -m pytest -q` (**30 en total**).
- Etiqueta [`v0.2-hito2`](https://github.com/JavierAlexander2001/tecnm-desarrollo-web/tree/v0.2-hito2/proyecto_integrador) en el commit acumulado `29d6831`.
- OpenAPI local: `http://127.0.0.1:8000/docs` (al iniciar la API).

## Siguiente

1. Revisar con ambos integrantes los casos 401/403 y cómo se asigna el rol admin.
2. Revisar migración, persistencia y transacciones del Hito 3.
3. Confirmar con el docente la convención de etiquetas: `v0.2-hito2` y `v0.3-hito3` apuntan al mismo commit acumulado.

## Bloqueos y riesgos

- No hay bloqueos técnicos registrados. Confirmar bloqueos reales con ambos integrantes.
- El código hasta Hito 3 entró acumulado; esta etiqueta no es una fotografía exclusiva del Hito 2.

## Demo de 3 minutos

Registrar usuario → iniciar sesión → crear y listar tablero → probar acceso sin token (401) → intentar acceso a recurso ajeno (403).

## Compromiso

Revisión de ambos integrantes, fecha oficial, responsable y firmas: **pendiente de completar por el equipo**.
