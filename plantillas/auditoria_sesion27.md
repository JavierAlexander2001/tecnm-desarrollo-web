# Bitácora de Requerimientos y Auditoría IA — Sesión 27
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Blindaje OWASP: Prevención Total de SQL Injection (SQLi)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Javier Alexander Aviles Darza]  
**Matrícula:** [23531054]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Demostración de vulnerabilidad SQLi en consulta cruda  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue entender cómo una consulta SQL podía ser vulnerable cuando se utilizaban directamente los datos ingresados por el usuario. También tuve que comprender cómo un apóstrofo podía modificar la consulta y provocar que se mostraran registros que no correspondían a la búsqueda. Para evitarlo, fue necesario utilizar consultas parametrizadas.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python, FastAPI y SQLite ejecutados en Google Colab. |
| **Rol (R)** | Desarrollador especializado en Python, FastAPI y seguridad de bases de datos. |
| **Especificación (E)** | Crear una API para buscar libros por título utilizando consultas parametrizadas. Registrar Cien años de soledad (ID 1) y Rayuela (ID 2). Evitar ataques SQL Injection y mantener funcionando la consulta por ID. |
| **Output (O)** | Código completo de app.py, con consultas SQL seguras y funcionamiento comprobado mediante el verificador del curso. |

### 2.2 Prompt Estructurado
```text
Actúa como un desarrollador especializado en Python,
FastAPI, SQLite y seguridad web.

Necesito crear una API que permita buscar libros por
título mediante GET /api/libros/buscar?titulo=...

La base de datos debe registrar dos libros:
- ID 1: Cien años de soledad.
- ID 2: Rayuela.

Utiliza consultas SQL parametrizadas para prevenir
ataques de SQL Injection. El payload
' OR '1'='1 debe tratarse como texto y devolver
una lista vacía, sin mostrar todos los registros.

También debe seguir funcionando la ruta
GET /api/libros/{id}.

Entrega el código completo de app.py, listo para
ejecutarse en Google Colab.
```

---

## 3. Código Devuelto por el Modelo
```python
# Código devuelto por el LLM
```

---

## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Auditoría con payloads de inyección SQL destructivos

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> 

---
**Firma digital:** [Usuario de GitHub]
