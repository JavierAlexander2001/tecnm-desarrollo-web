# Checkpoint del Proyecto Integrador

**Equipo:** Javier Alexander Aviles Darza y Leizi  
**Dominio:** Tablero → Tarea  
**Checkpoint:** 01  
**Hito en curso:** 1  
**Fecha:** 02/12/2026  
**Repositorio:** https://github.com/JavierAlexander2001/tecnm-desarrollo-web

> Copia este archivo a `docs/checkpoint-01.md`. Extensión máxima: 1 página.  
> Entrega antes de la clase y prepárate para una demo de 3 minutos.

---

## 1. Hecho (con evidencia)

¿Qué funciona hoy? Sé concreto: rutas, flujos y pruebas que ya pasan.

- [x] API REST con FastAPI y almacenamiento en memoria — evidencia: `src/main.py`.
- [x] Creación y consulta de tableros y tareas relacionadas — evidencia: pruebas HTTP.
- [x] Validaciones y manejo de errores HTTP — evidencia: tag `v0.1-hito1`.

**Tag o commit actual:** `v0.1-hito1`  
**Pruebas en verde:** 11/11 casos del verificador y 8/8 pruebas de pytest.  
**OpenAPI:** `http://localhost:8000/docs`

## 2. Siguiente

¿Qué falta para cerrar el hito? Ordena por prioridad.

1. [ ] Guardar las capturas de evidencia en `docs/Evidencias/`.
2. [ ] Preparar y comprobar la demostración de 3 minutos.
3. [ ] Revisar las instrucciones de ejecución del README.

**Fecha estimada de cierre:** Pendiente de confirmar.

## 3. Bloqueo

Sin bloqueos por ahora.

## 4. Demo de 3 minutos

¿Qué mostrarías si te tocara hoy? Escribe el guion breve:

1. Abrir Swagger (`/docs`) y mostrar los endpoints de la API.
2. Mostrar los modelos y validaciones de OpenAPI.
3. Crear un tablero mediante `POST /api/tableros`.
4. Crear una tarea mediante `POST /api/tableros/1/tareas`.
5. Consultar y eliminar una tarea.
6. Mostrar un error controlado 422 y un recurso inexistente 404.

## 5. Evidencia de pruebas

Pega la salida resumida de la suite:

```text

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


```

## 6. Preguntas para el docente

- ¿Las capturas de Swagger y pytest deben guardarse dentro de `docs/Evidencias/`?
- ¿La demostración del Hito 1 se realizará individualmente?

## 7. Compromiso del equipo

- [x] Se revisó el checkpoint y el avance del proyecto.
- [ ] Ambos integrantes revisaron las evidencias pendientes.
- [ ] El siguiente paso tiene responsable y fecha.
- [x] El repositorio está actualizado y el tag es accesible.

**Firmas:** Javier Alexander Aviles Darza · Leizi
