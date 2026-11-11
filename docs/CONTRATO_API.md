# BOXSTONE
# MathEngine — CONTRATO DE API

**Código:** ME-009
**Versión:** 1.0.0
**Fecha:** 10 de noviembre de 2026
**Estado:** Aprobado
**Fecha de aprobación:** 10 de noviembre de 2026
**Documento relacionado:** ME-001 — Anteproyecto de software
**Documento relacionado:** ME-002 — Diseño general y diagramas
**Documento relacionado:** ME-003 — Especificación de requisitos
**Documento relacionado:** ME-004 — Casos de uso y diagramas de interacción
**Documento relacionado:** ME-005 — Diseño funcional y especificación detallada de módulos
**Documento relacionado:** ME-006 — Catálogo de módulos matemáticos y científicos
**Documento relacionado:** ME-007 — Arquitectura técnica detallada
**Documento relacionado:** ME-008 — Estructura del proyecto
**Documento relacionado:** ME-010 — Norma de validación matemática y seguridad de entrada
**Documento relacionado:** ME-011 — Política de pruebas y validación matemática
**Documento relacionado:** ME-012 — Convenciones de código y estilo
**Documento relacionado:** ME-013 — Estrategia de ejecución en PC y dispositivos móviles
**Documento relacionado:** LICENSE — Licencia de software propietario
**Documento relacionado:** THIRD_PARTY_NOTICES.md — Avisos de terceros

**Titular del proyecto:** BoxStone
**Identificador técnico:** kjwank

© 2026 BoxStone. Todos los derechos reservados.

---

# 1. PROPÓSITO

Definir el contrato oficial de la API de MathEngine, estableciendo los endpoints disponibles, la estructura de las solicitudes y respuestas, los códigos de estado, el manejo de errores y las reglas de versionado.

Este documento constituye la referencia obligatoria para el desarrollo del backend y del frontend. Ninguna implementación podrá desviarse de este contrato sin registrar formalmente la modificación correspondiente.

# 2. ALCANCE

Este documento comprende:

- Las convenciones generales de la API.
- La estructura uniforme de solicitud y respuesta.
- Los códigos de estado HTTP y su correspondencia con ME-010.
- El catálogo de endpoints de la Etapa 1.
- Ejemplos de solicitud y respuesta.
- Las reglas de versionado.
- La integración con el historial (ME-T03).
- Las consideraciones de seguridad y CORS.

No comprende:

- La implementación concreta de los endpoints.
- Los algoritmos internos de cada módulo matemático.
- Las convenciones de código (documento ME-012).
- La política de pruebas (documento ME-011).
- Los términos legales de la licencia (documento `LICENSE`).

# 3. CONVENCIONES GENERALES

1. **Base URL:** `http://<host>:8000/api/v1`
2. **Formato:** JSON en solicitudes y respuestas, con codificación UTF-8.
3. **Método:** todas las operaciones matemáticas usan `POST`, salvo las consultas de estado que usan `GET`.
4. **Versionado:** el número de versión forma parte de la ruta (`/api/v1/...`).
5. **Nombres:** rutas en minúsculas, con palabras separadas por guion bajo cuando sea necesario. Sin acentos ni caracteres especiales.
6. **Autenticación:** no se implementa autenticación en la Etapa 1. El acceso se limita a la red local conforme a ME-013.
7. **CORS:** se habilitará para el origen del frontend en desarrollo (`http://localhost:5173`) y para la IP local en uso desde móviles.
8. **Content-Type:** `application/json` obligatorio en solicitudes.
9. **Zona horaria:** todas las marcas de tiempo se expresan en UTC con formato ISO 8601.
10. **Licencia:** toda respuesta y todo artefacto generado por la API está sujeto a la licencia propietaria del producto (`LICENSE`).

# 4. ESTRUCTURA UNIFORME DE RESPUESTA

Todas las respuestas, exitosas o no, comparten la misma estructura:

```json
{
  "ok": true,
  "data": { },
  "error": null,
  "warnings": [],
  "trace_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890"
}
```

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `ok` | booleano | `true` si la operación se completó, `false` en caso contrario |
| `data` | objeto o null | Resultado de la operación cuando `ok` es `true` |
| `error` | objeto o null | Detalle del error cuando `ok` es `false` |
| `warnings` | arreglo | Advertencias no bloqueantes emitidas por el motor |
| `trace_id` | cadena | Identificador único de la operación, para trazabilidad (ME-010 sección 10) |

## 4.1. Estructura del objeto `error`

```json
{
  "code": "E-ENT-04",
  "message": "Sintaxis inválida en la expresión.",
  "details": "Se esperaba un operador entre 'x' y '2'.",
  "module": "calculus",
  "operation": "integrate"
}
```

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `code` | cadena | Código de error conforme a ME-010 sección 9 |
| `message` | cadena | Mensaje orientado al usuario, en español |
| `details` | cadena o null | Detalle técnico adicional, sin exponer información interna sensible |
| `module` | cadena | Módulo que originó el error |
| `operation` | cadena | Operación solicitada |

## 4.2. Estructura de una advertencia

```json
{
  "code": "W-VER-01",
  "message": "No fue posible verificar el resultado mediante sustitución."
}
```

Las advertencias no interrumpen la operación. Se presentan al usuario junto con el resultado.

# 5. CÓDIGOS DE ESTADO HTTP

| Código HTTP | Cuándo se usa | Correspondencia con ME-010 |
|-------------|---------------|----------------------------|
| 200 OK | Operación completada correctamente | — |
| 400 Bad Request | Error de entrada (formato, sintaxis, lista blanca) | E-ENT-01 a E-ENT-06 |
| 408 Request Timeout | Tiempo de ejecución excedido | E-CAL-01 |
| 422 Unprocessable Entity | Error de dominio o resultado no verificable | E-DOM-01, E-CAL-04 |
| 500 Internal Server Error | Error interno del motor | E-CAL-05 |
| 503 Service Unavailable | Módulo no disponible | E-SIS-01 |

Regla: el campo `error.code` siempre estará presente cuando `ok` sea `false`, independientemente del código HTTP.

# 6. CATÁLOGO DE ENDPOINTS — ETAPA 1

Los endpoints de la Etapa 1 corresponden a los módulos ME-M01 (Álgebra), ME-M02 (Cálculo diferencial), ME-M03 (Cálculo integral) y ME-M06 (Álgebra lineal), conforme a ME-006.

## 6.1. Endpoints de estado

### GET /api/v1/health

Verifica que el backend está disponible.

**Respuesta 200:**
```json
{
  "ok": true,
  "data": {
    "status": "ok",
    "version": "1.0.0"
  },
  "error": null,
  "warnings": [],
  "trace_id": "..."
}
```

### GET /api/v1/modules

Devuelve el catálogo de módulos y operaciones disponibles.

**Respuesta 200:**
```json
{
  "ok": true,
  "data": {
    "modules": [
      {
        "id": "algebra",
        "name": "Álgebra y fundamentos matemáticos",
        "operations": ["simplify", "factor", "expand", "solve"]
      },
      {
        "id": "calculus",
        "name": "Cálculo diferencial e integral",
        "operations": ["limit", "differentiate", "integrate", "definite_integral"]
      },
      {
        "id": "linear_algebra",
        "name": "Álgebra lineal",
        "operations": ["determinant", "inverse", "solve_system"]
      }
    ]
  },
  "error": null,
  "warnings": [],
  "trace_id": "..."
}
```

## 6.2. Endpoints de álgebra

### POST /api/v1/algebra/simplify

**Solicitud:**
```json
{
  "expression": "(x^2 - 1) / (x - 1)"
}
```

**Respuesta 200:**
```json
{
  "ok": true,
  "data": {
    "input": "(x^2 - 1) / (x - 1)",
    "result": "x + 1",
    "result_latex": "x + 1",
    "exact": true,
    "steps": [
      {
        "index": 1,
        "description": "Factorizar el numerador como diferencia de cuadrados.",
        "expression": "(x - 1)(x + 1) / (x - 1)"
      },
      {
        "index": 2,
        "description": "Cancelar el factor común (x - 1).",
        "expression": "x + 1"
      }
    ],
    "verification": {
      "method": "substitution",
      "passed": true
    }
  },
  "error": null,
  "warnings": [],
  "trace_id": "..."
}
```

### POST /api/v1/algebra/factor

**Solicitud:**
```json
{
  "expression": "x^2 - 5x + 6"
}
```

**Respuesta 200:**
```json
{
  "ok": true,
  "data": {
    "input": "x^2 - 5x + 6",
    "result": "(x - 2)(x - 3)",
    "result_latex": "(x - 2)(x - 3)",
    "exact": true,
    "steps": [],
    "verification": { "method": "expand", "passed": true }
  },
  "error": null,
  "warnings": [],
  "trace_id": "..."
}
```

### POST /api/v1/algebra/expand

**Solicitud:**
```json
{
  "expression": "(x + 1)^3"
}
```

**Respuesta 200:**
```json
{
  "ok": true,
  "data": {
    "input": "(x + 1)^3",
    "result": "x^3 + 3x^2 + 3x + 1",
    "result_latex": "x^{3} + 3x^{2} + 3x + 1",
    "exact": true,
    "steps": [],
    "verification": { "method": "factor", "passed": true }
  },
  "error": null,
  "warnings": [],
  "trace_id": "..."
}
```

### POST /api/v1/algebra/solve

**Solicitud:**
```json
{
  "equation": "x^2 - 5x + 6 = 0",
  "variable": "x"
}
```

**Respuesta 200:**
```json
{
  "ok": true,
  "data": {
    "input": "x^2 - 5x + 6 = 0",
    "variable": "x",
    "solutions": ["2", "3"],
    "solutions_latex": ["2", "3"],
    "solution_type": "multiple",
    "exact": true,
    "steps": [],
    "verification": { "method": "substitution", "passed": true }
  },
  "error": null,
  "warnings": [],
  "trace_id": "..."
}
```

## 6.3. Endpoints de cálculo

### POST /api/v1/calculus/limit

**Solicitud:**
```json
{
  "expression": "sin(x)/x",
  "variable": "x",
  "point": "0"
}
```

**Respuesta 200:**
```json
{
  "ok": true,
  "data": {
    "input": "sin(x)/x",
    "variable": "x",
    "point": "0",
    "result": "1",
    "result_latex": "1",
    "exact": true,
    "steps": [],
    "verification": { "method": "numeric", "passed": true }
  },
  "error": null,
  "warnings": [],
  "trace_id": "..."
}
```

### POST /api/v1/calculus/differentiate

**Solicitud:**
```json
{
  "expression": "x^3 + 2x",
  "variable": "x",
  "order": 1
}
```

**Respuesta 200:**
```json
{
  "ok": true,
  "data": {
    "input": "x^3 + 2x",
    "variable": "x",
    "order": 1,
    "result": "3x^2 + 2",
    "result_latex": "3x^{2} + 2",
    "exact": true,
    "steps": [],
    "verification": { "method": "integrate", "passed": true }
  },
  "error": null,
  "warnings": [],
  "trace_id": "..."
}
```

### POST /api/v1/calculus/integrate

Integral indefinida.

**Solicitud:**
```json
{
  "expression": "x^2",
  "variable": "x"
}
```

**Respuesta 200:**
```json
{
  "ok": true,
  "data": {
    "input": "x^2",
    "variable": "x",
    "type": "indefinite",
    "result": "x^3/3 + C",
    "result_latex": "\\frac{x^{3}}{3} + C",
    "exact": true,
    "steps": [
      {
        "index": 1,
        "description": "Aplicar la regla de la potencia.",
        "expression": "x^3/3 + C"
      }
    ],
    "verification": { "method": "differentiate", "passed": true }
  },
  "error": null,
  "warnings": [],
  "trace_id": "..."
}
```

### POST /api/v1/calculus/definite_integral

Integral definida.

**Solicitud:**
```json
{
  "expression": "x^2",
  "variable": "x",
  "lower": "0",
  "upper": "1"
}
```

**Respuesta 200:**
```json
{
  "ok": true,
  "data": {
    "input": "x^2",
    "variable": "x",
    "type": "definite",
    "lower": "0",
    "upper": "1",
    "result": "1/3",
    "result_latex": "\\frac{1}{3}",
    "exact": true,
    "steps": [],
    "verification": { "method": "differentiate", "passed": true }
  },
  "error": null,
  "warnings": [],
  "trace_id": "..."
}
```

## 6.4. Endpoints de álgebra lineal

### POST /api/v1/linear_algebra/determinant

**Solicitud:**
```json
{
  "matrix": [[1, 2], [3, 4]]
}
```

**Respuesta 200:**
```json
{
  "ok": true,
  "data": {
    "matrix": [[1, 2], [3, 4]],
    "result": "-2",
    "result_latex": "-2",
    "exact": true,
    "steps": [],
    "verification": { "method": "alternative", "passed": true }
  },
  "error": null,
  "warnings": [],
  "trace_id": "..."
}
```

### POST /api/v1/linear_algebra/inverse

**Solicitud:**
```json
{
  "matrix": [[1, 2], [3, 4]]
}
```

**Respuesta 200:**
```json
{
  "ok": true,
  "data": {
    "matrix": [[1, 2], [3, 4]],
    "result": [["-2", "1"], ["1.5", "-0.5"]],
    "result_latex": "\\begin{pmatrix} -2 & 1 \\\\ 1.5 & -0.5 \\end{pmatrix}",
    "exact": false,
    "steps": [],
    "verification": { "method": "multiply", "passed": true }
  },
  "error": null,
  "warnings": [],
  "trace_id": "..."
}
```

### POST /api/v1/linear_algebra/solve_system

**Solicitud:**
```json
{
  "equations": ["x + y = 3", "x - y = 1"],
  "variables": ["x", "y"]
}
```

**Respuesta 200:**
```json
{
  "ok": true,
  "data": {
    "equations": ["x + y = 3", "x - y = 1"],
    "variables": ["x", "y"],
    "solutions": { "x": "2", "y": "1" },
    "solution_type": "unique",
    "exact": true,
    "steps": [],
    "verification": { "method": "substitution", "passed": true }
  },
  "error": null,
  "warnings": [],
  "trace_id": "..."
}
```

# 7. EJEMPLOS DE ERROR

## 7.1. Error de sintaxis (400)

**Solicitud:**
```json
{
  "expression": "x ++ 2"
}
```

**Respuesta 400:**
```json
{
  "ok": false,
  "data": null,
  "error": {
    "code": "E-ENT-04",
    "message": "Sintaxis inválida en la expresión.",
    "details": "Operador duplicado.",
    "module": "algebra",
    "operation": "simplify"
  },
  "warnings": [],
  "trace_id": "..."
}
```

## 7.2. Función no permitida (400)

**Solicitud:**
```json
{
  "expression": "__import__('os').system('ls')"
}
```

**Respuesta 400:**
```json
{
  "ok": false,
  "data": null,
  "error": {
    "code": "E-ENT-05",
    "message": "La expresión contiene funciones o símbolos no permitidos.",
    "details": "Nombre no incluido en la lista blanca.",
    "module": "algebra",
    "operation": "simplify"
  },
  "warnings": [],
  "trace_id": "..."
}
```

## 7.3. Tiempo excedido (408)

**Respuesta 408:**
```json
{
  "ok": false,
  "data": null,
  "error": {
    "code": "E-CAL-01",
    "message": "El cálculo excedió el tiempo máximo permitido.",
    "details": null,
    "module": "calculus",
    "operation": "integrate"
  },
  "warnings": [],
  "trace_id": "..."
}
```

## 7.4. Sin solución (422)

**Respuesta 422:**
```json
{
  "ok": false,
  "data": null,
  "error": {
    "code": "E-CAL-03",
    "message": "No se encontró solución dentro de las condiciones dadas.",
    "details": null,
    "module": "algebra",
    "operation": "solve"
  },
  "warnings": [],
  "trace_id": "..."
}
```

# 8. ESTRUCTURA DE `data` POR TIPO DE OPERACIÓN

Cada operación devuelve un objeto `data` con campos comunes y campos específicos.

## 8.1. Campos comunes

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `input` | cadena u objeto | Entrada normalizada |
| `result` | cadena u objeto | Resultado principal |
| `result_latex` | cadena u objeto | Resultado en notación LaTeX para renderizado con KaTeX |
| `exact` | booleano | `true` si el resultado es exacto, `false` si es aproximado |
| `steps` | arreglo | Pasos de resolución, cuando estén disponibles |
| `verification` | objeto | Resultado de la verificación conforme a ME-010 sección 8 |

## 8.2. Estructura de un paso

```json
{
  "index": 1,
  "description": "Texto descriptivo del paso.",
  "expression": "Expresión matemática del paso."
}
```

## 8.3. Estructura de la verificación

```json
{
  "method": "substitution",
  "passed": true
}
```

Métodos admitidos: `substitution`, `differentiate`, `integrate`, `numeric`, `expand`, `factor`, `multiply`, `alternative`.

# 9. REGLAS DE VERSIONADO

1. La versión de la API se expresa en la ruta: `/api/v1`, `/api/v2`, etc.
2. Un cambio **compatible** (agregar un campo opcional, agregar un endpoint) mantiene la versión.
3. Un cambio **incompatible** (eliminar un campo, cambiar el tipo de un campo, cambiar la semántica de un error) requiere una nueva versión mayor (`/api/v2`).
4. Durante la Etapa 1, solo existirá `/api/v1`.
5. El campo `version` de `/api/v1/health` reflejará la versión de la API.

# 10. INTEGRACIÓN CON EL HISTORIAL

Conforme a ME-T03, cada operación podrá registrarse en el historial. El contrato de la API no obliga a que el registro sea automático; el frontend podrá decidir cuándo conservar una operación.

Cuando el registro esté habilitado, el backend deberá conservar:

- La expresión original.
- La expresión normalizada.
- El módulo y la operación.
- El resultado y su clasificación.
- Las advertencias.
- El `trace_id` y la marca de tiempo UTC.

Los endpoints del historial se definirán en una versión posterior del contrato, cuando ME-T03 entre en implementación.

# 11. SEGURIDAD, CORS Y LICENCIA

## 11.1. Seguridad y CORS

1. No se implementa autenticación en la Etapa 1.
2. El backend solo aceptará conexiones desde la red local conforme a ME-013.
3. Se habilitará CORS para:
   - `http://localhost:5173` (frontend en desarrollo en la PC).
   - La dirección IP local de la PC cuando se acceda desde móviles.
4. No se aceptarán solicitudes con `Content-Type` distinto de `application/json`.
5. No se aceptarán cuerpos de solicitud que superen el tamaño máximo definido en ME-010.
6. Toda entrada será validada conforme a ME-010 antes de llegar al motor matemático.

## 11.2. Licencia

La API y todos sus artefactos están sujetos a la licencia propietaria del producto (`LICENSE`).

1. El código fuente de la API no se distribuye.
2. El binario o paquete distribuido debe incluir `LICENSE` y `THIRD_PARTY_NOTICES.md`, conforme a ME-013 sección 6.3.
3. Las respuestas de la API pueden ser utilizadas por el usuario conforme a los términos de la licencia adquirida.
4. No se permite el uso de la API para desarrollar productos competidores.

# 12. RIESGOS IDENTIFICADOS

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Cambios en el contrato que rompan el frontend | Alto | Reglas de versionado y registro de cambios |
| Exposición de errores internos al usuario | Medio | Estructura uniforme de error y mensajes controlados |
| Inconsistencia entre el contrato y la implementación | Alto | Revisión del contrato antes de implementar cada endpoint |
| Falta de trazabilidad de operaciones | Medio | `trace_id` obligatorio en todas las respuestas |
| Crecimiento no controlado del contrato | Bajo | Endpoints específicos y catálogo cerrado por etapa |
| Distribución de binarios sin `LICENSE` ni `THIRD_PARTY_NOTICES.md` | Alto | Inclusión obligatoria en todo release (verificado en el procedimiento de release) |

# 13. DECISIONES PENDIENTES

1. Definición de los endpoints del historial (ME-T03).
2. Definición de los endpoints de los módulos de Etapa 2 y posteriores.
3. Definición del formato de exportación de resultados, cuando corresponda.
4. Definición del tamaño máximo de solicitud, alineado con ME-010.
5. Definición de los mensajes orientados al usuario por cada código de error.

# 14. CONTROL DE VERSIONES

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 0.1.0 | 10/11/2026 | Creación inicial del contrato de API (borrador). |
| 1.0.0 | 10/11/2026 | Aprobación formal del contrato de API. |

# 15. ESTADO DEL DOCUMENTO

**Estado actual:** Aprobado.

Este documento ha sido revisado y aprobado por BoxStone y constituye la referencia oficial del contrato de API de MathEngine.

Las modificaciones posteriores deberán registrarse en el control de versiones y en `CHANGELOG.md`.

---

**BOXSTONE**
Titular y responsable del proyecto MathEngine.

© 2026 BoxStone. Todos los derechos reservados.