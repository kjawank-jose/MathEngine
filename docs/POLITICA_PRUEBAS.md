# BOXSTONE
# MathEngine — POLÍTICA DE PRUEBAS Y VALIDACIÓN MATEMÁTICA

**Código:** ME-011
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
**Documento relacionado:** ME-009 — Contrato de API
**Documento relacionado:** ME-010 — Norma de validación matemática y seguridad de entrada
**Documento relacionado:** ME-013 — Estrategia de ejecución en PC y dispositivos móviles

**Titular del proyecto:** BoxStone
**Identificador técnico:** kjwank

© 2026 BoxStone. Todos los derechos reservados.

---

# 1. PROPÓSITO

Definir la política oficial de pruebas y validación matemática de MathEngine, estableciendo los niveles de prueba, los tipos de casos, los criterios mínimos por módulo, el catálogo inicial de casos de referencia y la definición de módulo terminado.

Este documento desarrolla los criterios de calidad establecidos en ME-006, ME-007 y ME-010, y constituye la referencia obligatoria para la verificación de cada módulo matemático antes de considerarlo terminado.

# 2. ALCANCE

Este documento comprende:

- Los niveles de prueba adoptados.
- Los tipos de prueba matemática.
- Los criterios mínimos por módulo.
- El catálogo inicial de casos de referencia para la Etapa 1.
- La integración con las verificaciones de ME-010.
- La definición de módulo terminado.
- Las herramientas de prueba adoptadas.

No comprende:

- La implementación concreta de las pruebas.
- Los algoritmos internos de cada módulo.
- Las convenciones de código (documento ME-012).
- El contrato de API (documento ME-009).

# 3. PRINCIPIOS DE PRUEBA

1. **Trazabilidad.** Cada prueba deberá corresponder a un requisito, a una operación de ME-006 o a una regla de ME-010.
2. **Reproducibilidad.** Las pruebas deberán poder ejecutarse de forma determinista.
3. **Cobertura mínima.** Cada módulo deberá cubrir resultado correcto, entrada inválida y caso límite.
4. **Independencia.** Las pruebas de un módulo no deberán depender del estado de otro.
5. **Aislamiento.** Las pruebas no deberán depender de servicios externos ni de red.
6. **Rapidez.** Las pruebas unitarias deberán ejecutarse en segundos.
7. **Automatización.** La ejecución de pruebas deberá ser automatizable desde la línea de comandos.
8. **Claridad.** El nombre de cada prueba deberá describir qué se verifica y en qué condiciones.
9. **Verificación matemática.** Cuando sea posible, la prueba deberá comprobar el resultado mediante un método independiente, conforme a ME-010 sección 8.
10. **Regresión.** Toda corrección de un defecto deberá incorporar una prueba que lo cubra.

# 4. NIVELES DE PRUEBA

## 4.1. Pruebas unitarias

Verifican una función o componente aislado del motor matemático.

- Ubicación: `backend/tests/engines/<modulo>/`.
- Herramienta: `pytest`.
- Cobertura mínima por módulo: 80 % de líneas.
- Deben ejecutarse sin backend levantado y sin red.

## 4.2. Pruebas de integración

Verifican la interacción entre la capa de servicios, la capa de validación y un módulo del motor.

- Ubicación: `backend/tests/api/`.
- Herramienta: `pytest` con `TestClient` de FastAPI.
- Deben verificar que la respuesta cumple el contrato de ME-009.

## 4.3. Pruebas de contrato

Verifican que la respuesta de cada endpoint cumple exactamente la estructura definida en ME-009.

- Ubicación: `backend/tests/api/test_contract_*.py`.
- Deben verificar campos obligatorios, tipos y códigos de error.

## 4.4. Pruebas del frontend

Verifican componentes, hooks y funciones auxiliares del frontend.

- Ubicación: `frontend/src/**/__tests__/` o junto al archivo probado.
- Herramienta: `Vitest`.
- Cobertura mínima: 70 % de líneas en la Etapa 1.

## 4.5. Pruebas de extremo a extremo (futuro)

Verifican el flujo completo desde la interfaz hasta el motor.

- Se incorporarán cuando exista la primera versión funcional del frontend.
- Herramienta a definir en una versión posterior de este documento.

# 5. TIPOS DE PRUEBA MATEMÁTICA

Cada módulo implementado deberá incorporar, como mínimo, los siguientes tipos de prueba:

## 5.1. Resultado correcto

Verifica que una entrada válida produce el resultado esperado.

- Debe compararse contra un resultado de referencia documentado.
- Cuando sea posible, debe verificarse mediante un método independiente (sustitución, derivación, cálculo alternativo o numérico).

## 5.2. Entrada inválida

Verifica que una entrada no permitida es rechazada con el código de error correspondiente de ME-010.

- Debe cubrir al menos: sintaxis inválida, función no permitida y símbolo no permitido.

## 5.3. Caso límite

Verifica el comportamiento en los extremos documentados del módulo.

- Ejemplos: integral impropia, expresión vacía, variable no declarada, límite en el infinito.

## 5.4. Verificación de trazabilidad

Verifica que la respuesta contiene `trace_id` y que la operación puede reconstruirse a partir de los datos registrados.

## 5.5. Prueba de regresión

Toda corrección de un defecto deberá incorporar una prueba que reproduzca el defecto y confirme su corrección.

# 6. CRITERIOS MÍNIMOS POR MÓDULO

Antes de considerar terminado un módulo, deberá cumplir:

1. Al menos una prueba de **resultado correcto** por operación declarada.
2. Al menos una prueba de **entrada inválida** por tipo de error admitido.
3. Al menos una prueba de **caso límite** por cada límite documentado en ME-010.
4. Cobertura de líneas ≥ 80 % en el módulo.
5. Todas las pruebas deben pasar en la ejecución local.
6. La respuesta debe cumplir el contrato de ME-009.
7. La verificación matemática debe estar documentada en la prueba o en el catálogo de referencia.

# 7. CATÁLOGO INICIAL DE CASOS DE REFERENCIA — ETAPA 1

Los siguientes casos constituyen la base mínima de verificación para los módulos de la Etapa 1.

## 7.1. Álgebra (ME-M01)

| Caso | Entrada | Resultado esperado | Verificación |
|------|---------|--------------------|--------------|
| Simplificación | `(x^2 - 1)/(x - 1)` | `x + 1` | Sustitución |
| Factorización | `x^2 - 5x + 6` | `(x - 2)(x - 3)` | Expansión |
| Expansión | `(x + 1)^3` | `x^3 + 3x^2 + 3x + 1` | Factorización |
| Ecuación cuadrática | `x^2 - 5x + 6 = 0` | `x = 2, x = 3` | Sustitución |

## 7.2. Cálculo diferencial (ME-M02)

| Caso | Entrada | Resultado esperado | Verificación |
|------|---------|--------------------|--------------|
| Límite notable | `sin(x)/x`, `x → 0` | `1` | Numérica |
| Derivada polinómica | `x^3 + 2x`, orden 1 | `3x^2 + 2` | Integración |
| Derivada trigonométrica | `sin(x)`, orden 1 | `cos(x)` | Numérica |

## 7.3. Cálculo integral (ME-M03)

| Caso | Entrada | Resultado esperado | Verificación |
|------|---------|--------------------|--------------|
| Integral de potencia | `x^2` | `x^3/3 + C` | Derivación |
| Integral definida | `x^2`, `[0,1]` | `1/3` | Derivación |
| Integral trigonométrica | `cos(x)` | `sin(x) + C` | Derivación |

## 7.4. Álgebra lineal (ME-M06)

| Caso | Entrada | Resultado esperado | Verificación |
|------|---------|--------------------|--------------|
| Determinante 2×2 | `[[1,2],[3,4]]` | `-2` | Cálculo alternativo |
| Inversa 2×2 | `[[1,2],[3,4]]` | `[[-2,1],[1.5,-0.5]]` | Multiplicación |
| Sistema 2×2 | `x+y=3`, `x-y=1` | `x=2, y=1` | Sustitución |

## 7.5. Casos de entrada inválida comunes

| Caso | Entrada | Código esperado |
|------|---------|-----------------|
| Expresión vacía | `""` | `E-ENT-01` |
| Expresión demasiado larga | Cadena de más de 1000 caracteres | `E-ENT-02` |
| Caracteres no permitidos | `x @ 2` | `E-ENT-03` |
| Sintaxis inválida | `x ++ 2` | `E-ENT-04` |
| Función no permitida | `__import__('os')` | `E-ENT-05` |
| Símbolo no permitido | `foo(x)` | `E-ENT-06` |

# 8. INTEGRACIÓN CON ME-010

Cada prueba deberá respetar las reglas de ME-010:

1. Las pruebas de entrada inválida deberán comprobar el código de error exacto.
2. Las pruebas de resultado correcto deberán incluir el método de verificación utilizado.
3. Las pruebas de caso límite deberán comprobar el comportamiento documentado en ME-010 sección 7.
4. Las pruebas de trazabilidad deberán comprobar la presencia y unicidad del `trace_id`.
5. Ninguna prueba deberá superar los límites de tiempo y memoria definidos en ME-010.

# 9. HERRAMIENTAS ADOPTADAS

| Nivel | Herramienta | Justificación |
|-------|-------------|---------------|
| Backend unitario e integración | `pytest` | Estándar de la comunidad Python, compatible con FastAPI |
| Cobertura backend | `pytest-cov` | Integración directa con `pytest` |
| Frontend | `Vitest` | Integrado con Vite, coherente con el stack adoptado |
| Cobertura frontend | `@vitest/coverage-v8` | Integración directa con `Vitest` |

No se incorporarán herramientas de prueba que impliquen costos o dependencias de servicios externos, conforme a ME-007.

# 10. EJECUCIÓN DE PRUEBAS

## 10.1. Backend

```text
cd backend
pytest
pytest --cov=app --cov-report=term-missing
```

## 10.2. Frontend

```text
cd frontend
npm run test
npm run test:coverage
```

## 10.3. Integración continua

La ejecución automática de pruebas se realizará mediante GitHub Actions, conforme a ME-007. El flujo deberá ejecutarse en cada push y en cada pull request.

# 11. DEFINICIÓN DE MÓDULO TERMINADO

Un módulo matemático se considerará terminado cuando cumpla **todos** los siguientes criterios:

1. Está implementado conforme a ME-008 y ME-012.
2. Tiene pruebas de resultado correcto, entrada inválida y caso límite para cada operación declarada.
3. La cobertura de líneas es ≥ 80 %.
4. Todas las pruebas pasan localmente y en integración continua.
5. Las respuestas cumplen el contrato de ME-009.
6. La validación cumple ME-010.
7. La documentación del módulo está actualizada en `docs/`.
8. El módulo está registrado en `ESTADO_PROYECTO.md` y en `CHANGELOG.md`.
9. El módulo ha sido revisado y aprobado por BoxStone.

# 12. RIESGOS IDENTIFICADOS

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Pruebas insuficientes que dejen pasar errores matemáticos | Alto | Criterios mínimos por módulo y catálogo de referencia |
| Pruebas dependientes del entorno | Medio | Aislamiento y uso de datos deterministas |
| Cobertura alta sin verificación matemática real | Medio | Obligatoriedad de métodos de verificación independientes |
| Pruebas lentas que desincentiven su ejecución | Bajo | Pruebas unitarias rápidas y separación de niveles |
| Falta de integración continua | Medio | Configuración de GitHub Actions desde la Etapa 1 |

# 13. DECISIONES PENDIENTES

1. Definición de la herramienta de pruebas de extremo a extremo.
2. Ampliación del catálogo de referencia para la Etapa 2.
3. Definición de los umbrales de cobertura para etapas posteriores.
4. Definición de los criterios de aceptación específicos por módulo.

# 14. CONTROL DE VERSIONES

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 0.1.0 | 10/11/2026 | Creación inicial de la política de pruebas (borrador). |
| 1.0.0 | 10/11/2026 | Aprobación formal de la política de pruebas. |

# 15. ESTADO DEL DOCUMENTO

**Estado actual:** Aprobado.

Este documento ha sido revisado y aprobado por BoxStone y constituye la referencia oficial de la política de pruebas de MathEngine.

Las modificaciones posteriores deberán registrarse en el control de versiones y en `CHANGELOG.md`.

---

**BOXSTONE**
Titular y responsable del proyecto MathEngine.

© 2026 BoxStone. Todos los derechos reservados.