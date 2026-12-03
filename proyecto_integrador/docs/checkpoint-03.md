# Checkpoint 03 · Ensayo del Hito 4

**Equipo:** Javier Alexander Aviles Darza y Leszi Astril Cabrera Tuz  
**Dominio:** Tablero → Tarea  
**Sesión objetivo:** 35 · **Fecha de preparación:** 03/12/2026  
**Fecha oficial de entrega:** confirmar con el calendario del curso  
**Repositorio:** https://github.com/JavierAlexander2001/tecnm-desarrollo-web

> La guía asigna este checkpoint al ensayo del Hito 4. Este documento registra el estado real; no afirma que el producto final ya esté construido.

## Hecho y evidencia

- API con persistencia SQLite, migración Alembic, transacciones, búsqueda parametrizada y CORS configurable.
- Suite actual del Hito 3: **12 pruebas aprobadas** dentro de `python -m pytest -q` (**30 en total**). `alembic upgrade head` y `alembic downgrade base` se ejecutaron con una base temporal y terminaron correctamente.
- Etiqueta [`v0.3-hito3`](https://github.com/JavierAlexander2001/tecnm-desarrollo-web/tree/v0.3-hito3/proyecto_integrador), commit `29d6831`.
- No hay evidencia de interfaz, Docker ni E2E todavía. `frontend/` solo tiene un marcador de carpeta vacía.

## Riesgos de cierre y siguiente

1. Construir la SPA de login, lista, creación y eliminación.
2. Añadir Dockerfile y flujo E2E.
3. Ensayar demo de cinco minutos y guardar captura/video o salida reproducible en `docs/evidencias/`.
4. Revisar que ambos integrantes puedan explicar el flujo completo.

## Guion de ensayo actual

Mostrar `/health` y `/docs` → registro/login → crear tablero y tarea → filtrar/listar → probar 401/403/422 → mostrar persistencia tras reiniciar.

## Pregunta para el docente

¿Las etiquetas `v0.2-hito2` y `v0.3-hito3` en el mismo commit acumulado son aceptables, o se requieren snapshots separados?

## Compromiso

Fecha oficial, responsables, revisión de ambos integrantes y firmas: **pendiente de completar por el equipo**.
