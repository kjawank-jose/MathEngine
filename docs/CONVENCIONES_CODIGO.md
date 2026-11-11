# BOXSTONE
# MathEngine — CONVENCIONES DE CÓDIGO Y ESTILO

**Código:** ME-012
**Versión:** 1.1.0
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
**Documento relacionado:** ME-011 — Política de pruebas y validación matemática
**Documento relacionado:** ME-013 — Estrategia de ejecución en PC y dispositivos móviles
**Documento relacionado:** LICENSE — Licencia de software propietario
**Documento relacionado:** THIRD_PARTY_NOTICES.md — Avisos de terceros

**Titular del proyecto:** BoxStone
**Identificador técnico:** kjwank

© 2026 BoxStone. Todos los derechos reservados.

---

# 1. PROPÓSITO

Definir las convenciones oficiales de código y estilo de MathEngine, estableciendo las reglas de nomenclatura, organización, tipado, manejo de errores, documentación interna, formato, licencias en el código y control de versiones del código.

Este documento constituye la referencia obligatoria para la escritura de código en el backend y en el frontend. Su cumplimiento garantiza la legibilidad, la mantenibilidad, la coherencia del proyecto y el cumplimiento de la licencia propietaria.

# 2. ALCANCE

Este documento comprende:

- Convenciones de nomenclatura en Python y TypeScript.
- Convenciones de organización de archivos y módulos.
- Convenciones de tipado estático.
- Convenciones de manejo de errores.
- Convenciones de documentación interna del código.
- Herramientas de formato y linting adoptadas.
- Política de licencias aplicada al código fuente.
- Convenciones de commits y ramas.
- Reglas de revisión antes de integrar código.

No comprende:

- La estructura de carpetas (documento ME-008).
- El contrato de API (documento ME-009).
- Las reglas de validación matemática (documento ME-010).
- La política de pruebas (documento ME-011).
- Los términos legales de la licencia (documento `LICENSE`).
- El inventario de dependencias y sus licencias (documento `THIRD_PARTY_NOTICES.md`).

# 3. PRINCIPIOS GENERALES

1. **Claridad sobre ingenio.** El código debe ser fácil de leer, no ingenioso.
2. **Consistencia.** Las mismas construcciones se escriben de la misma forma en todo el proyecto.
3. **Tipado explícito.** Todo dato con significado debe tener tipo declarado.
4. **Errores explícitos.** No se silencian excepciones sin justificación.
5. **Nombres descriptivos.** Los nombres deben expresar intención, no abreviaturas opacas.
6. **Funciones pequeñas.** Cada función debe tener una responsabilidad clara.
7. **Sin código muerto.** No se conserva código comentado ni funciones sin uso.
8. **Sin dependencias innecesarias.** Cada dependencia debe estar justificada y registrada.
9. **Idioma de los identificadores.** Nombres en inglés; comentarios y mensajes al usuario en español.
10. **Automatización.** El formato y el linting no dependen de la disciplina manual; se ejecutan con herramientas.
11. **Cumplimiento de licencias.** Todo archivo fuente debe respetar la licencia propietaria del producto y las licencias de las dependencias.

# 4. CONVENCIONES DE NOMENCLATURA EN PYTHON

## 4.1. Reglas generales

| Elemento | Convención | Ejemplo |
|----------|------------|---------|
| Módulos y archivos | `snake_case` | `differential_equations.py` |
| Paquetes | `snake_case` | `linear_algebra/` |
| Clases | `PascalCase` | `IntegralSolver` |
| Funciones | `snake_case` | `compute_integral` |
| Variables | `snake_case` | `result_value` |
| Constantes | `UPPER_SNAKE_CASE` | `MAX_EXPRESSION_LENGTH` |
| Parámetros | `snake_case` | `expression`, `variable` |
| Atributos privados | prefijo `_` | `_cache`, `_internal_state` |
| Variables de tipo | `PascalCase` con `T` cuando aplique | `T`, `ResultType` |

## 4.2. Reglas adicionales

1. No se usan abreviaturas de una letra salvo en índices matemáticos (`x`, `y`, `n`, `i`) o en expresiones simbólicas.
2. No se usan nombres genéricos como `data`, `temp`, `value` sin calificador.
3. Los nombres de funciones deben empezar por un verbo: `compute_`, `validate_`, `parse_`, `build_`, `verify_`.
4. Los nombres booleanos deben empezar por `is_`, `has_`, `can_` o similar: `is_valid`, `has_solution`.
5. Los nombres de pruebas empiezan por `test_` y describen el comportamiento: `test_integrate_polynomial_returns_exact_result`.

# 5. CONVENCIONES DE NOMENCLATURA EN TYPESCRIPT

## 5.1. Reglas generales

| Elemento | Convención | Ejemplo |
|----------|------------|---------|
| Archivos de componentes | `PascalCase.tsx` | `MathInput.tsx` |
| Archivos no componentes | `camelCase.ts` | `apiClient.ts` |
| Componentes React | `PascalCase` | `MathInput` |
| Funciones | `camelCase` | `computeIntegral` |
| Variables | `camelCase` | `resultValue` |
| Constantes | `UPPER_SNAKE_CASE` | `MAX_EXPRESSION_LENGTH` |
| Tipos e interfaces | `PascalCase` | `IntegralResponse` |
| Hooks personalizados | `use` + `PascalCase` | `useMathApi` |
| Contextos | `PascalCase` + `Context` | `MathContext` |

## 5.2. Reglas adicionales

1. Los tipos e interfaces se declaran con `type` salvo que se requiera extensión, en cuyo caso se usa `interface`.
2. No se usa `any`. Cuando el tipo no puede precisarse, se usa `unknown` y se estrecha explícitamente.
3. Los componentes funcionales se declaran como funciones con tipo de retorno explícito cuando no sea obvio.
4. Las props se tipan con una interfaz nombrada: `MathInputProps`.
5. No se usan clases salvo que el framework lo requiera.

# 6. ORGANIZACIÓN DE ARCHIVOS Y MÓDULOS

## 6.1. Backend

1. Cada archivo contiene una responsabilidad clara.
2. Un módulo de `engines` no importa de otro módulo de `engines` salvo a través de `engines/common`.
3. Un archivo no debe superar las 400 líneas. Si lo hace, se divide por responsabilidad.
4. Los imports se organizan en tres grupos separados por una línea en blanco:
   - Bibliotecas estándar.
   - Bibliotecas de terceros.
   - Módulos internos del proyecto.
5. Los imports absolutos son preferidos sobre los relativos salvo dentro del mismo paquete.

## 6.2. Frontend

1. Cada componente vive en su propio archivo.
2. Los tipos compartidos se declaran en `src/types/`.
3. Las llamadas a la API se centralizan en `src/api/`.
4. No se escribe lógica de negocio en componentes de presentación.
5. Los estilos se declaran mediante Tailwind CSS cuando aplique, evitando CSS ad hoc salvo casos justificados.

# 7. TIPADO ESTÁTICO

## 7.1. Backend

1. Todas las funciones públicas deben tener anotaciones de tipo en parámetros y retorno.
2. Los objetos de transferencia usan modelos de Pydantic.
3. Se prohíbe el uso de `Any` salvo justificación documentada.
4. Las funciones que pueden devolver `None` se tipan explícitamente como `Optional[T]` o `T | None`.
5. La verificación se realiza con `mypy` en modo estricto.

## 7.2. Frontend

1. TypeScript se ejecuta en modo `strict`.
2. Los tipos de las respuestas de la API se declaran explícitamente y coinciden con ME-009.
3. No se usa `as` salvo para estrechar tipos de forma segura y justificada.
4. Se prohíbe `@ts-ignore` salvo justificación documentada.
5. La verificación se realiza con `tsc --noEmit` en la validación previa a integración.

# 8. MANEJO DE ERRORES

## 8.1. Backend

1. Las excepciones de dominio se declaran en `app/core/errors.py`.
2. Los manejadores globales traducen excepciones a respuestas de ME-009.
3. No se captura `Exception` de forma genérica salvo para registro controlado y posterior relanzamiento.
4. Los mensajes de error internos no se exponen al usuario final.
5. Los errores de validación se generan antes de llegar al motor matemático, conforme a ME-010.

## 8.2. Frontend

1. Los errores de la API se manejan en `src/api/` y se traducen a mensajes para el usuario.
2. No se muestran trazas técnicas al usuario.
3. Los errores se clasifican conforme a ME-010 y a ME-009.
4. Toda llamada a la API se envuelve en manejo explícito de errores.

# 9. DOCUMENTACIÓN INTERNA DEL CÓDIGO

## 9.1. Backend

1. Cada módulo público debe tener un docstring de módulo.
2. Cada clase pública debe tener un docstring de clase.
3. Cada función pública debe tener un docstring con:
   - Descripción breve.
   - Parámetros.
   - Retorno.
   - Excepciones que puede lanzar.
4. Los docstrings siguen el formato de Google Style.
5. Los comentarios internos explican el **porqué**, no el **qué**.

## 9.2. Frontend

1. Cada componente público debe tener un comentario de cabecera breve cuando su propósito no sea evidente.
2. Las funciones auxiliares y hooks deben tener un comentario breve de propósito.
3. Los comentarios no reemplazan nombres descriptivos.
4. No se documenta lo evidente.

# 10. HERRAMIENTAS DE FORMATO, LINTING Y DEPENDENCIAS

## 10.1. Backend

| Herramienta | Función | Configuración |
|-------------|---------|---------------|
| `ruff` | Linting y formateo | Configurado en `pyproject.toml` |
| `mypy` | Tipado estático | Modo estricto |
| `pytest` + `pytest-cov` | Pruebas y cobertura | Conforme a ME-011 |

Reglas de `ruff` adoptadas:

- Longitud máxima de línea: 100 caracteres.
- Imports ordenados.
- Sin variables sin uso.
- Sin comparaciones con `==` a `True`/`False`/`None`.
- Sin `print` en código de producción.

## 10.2. Frontend

| Herramienta | Función | Configuración |
|-------------|---------|---------------|
| `ESLint` | Linting | Configuración compartida en el repositorio |
| `Prettier` | Formateo | Configuración compartida en el repositorio |
| `tsc --noEmit` | Verificación de tipos | Modo `strict` |
| `Vitest` | Pruebas y cobertura | Conforme a ME-011 |

Reglas de `Prettier` adoptadas:

- Ancho de línea: 100 caracteres.
- Comillas simples.
- Punto y coma final.
- Sin tabulaciones; indentación con 2 espacios.

Todas las herramientas adoptadas son gratuitas y de código abierto, conforme a ME-007.

## 10.3. Gestión de dependencias

1. Toda dependencia nueva debe declararse con versión fijada (`==` en `requirements.txt` o versión exacta en `package.json`).
2. Se prohíbe incorporar dependencias con licencia **GPL, AGPL u otra licencia copyleft** que obligue a liberar el código fuente del proyecto, salvo autorización expresa y documentada del Titular.
3. Solo se admiten dependencias con licencias permisivas: MIT, BSD, Apache 2.0, PSF o dominio público.
4. Antes de incorporar una nueva dependencia, se debe:
   - Verificar su licencia.
   - Confirmar que es permisiva.
   - Registrarla en `THIRD_PARTY_NOTICES.md`.
   - Actualizar el `CHANGELOG.md`.
5. La verificación automática de dependencias podrá incorporarse en el flujo de integración continua cuando esté disponible.

# 11. POLÍTICA DE LICENCIAS EN EL CÓDIGO FUENTE

## 11.1. Cabecera de copyright obligatoria

Todo archivo fuente nuevo del proyecto (`.py`, `.ts`, `.tsx`, `.js`, `.css`, `.html`, `.sql`, etc.) deberá incluir una cabecera con el aviso de derechos reservados de BoxStone.

### Formato para Python

```python
# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.
```

### Formato para TypeScript / JavaScript

```typescript
// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.
```

### Formato para CSS / HTML / SQL / otros

Se utiliza la sintaxis de comentarios correspondiente al lenguaje, manteniendo el mismo contenido.

## 11.2. Reglas adicionales

1. No se eliminarán ni alterarán las cabeceras de copyright de los archivos existentes.
2. No se incorporará código de terceros sin conservar su cabecera de copyright original.
3. No se atribuirá a BoxStone la titularidad de código de terceros.
4. Los archivos generados automáticamente (por ejemplo, migraciones, compilados o artefactos de build) pueden omitir la cabecera, pero no deben versionarse en el repositorio.
5. Los archivos de configuración de terceros (por ejemplo, `package.json`, `tsconfig.json`, `pyproject.toml`) mantienen su formato propio; la cabecera se aplicará solo cuando el formato lo permita.

## 11.3. Archivos exentos

Quedan exentos de la cabecera obligatoria:

- Archivos de documentación en Markdown (llevan su propio encabezado).
- Archivos de configuración generados por herramientas.
- Archivos de datos (JSON, CSV, etc.) que no admitan comentarios.
- Archivos de bloqueo (`package-lock.json`, `requirements.lock`, etc.).

# 12. CONVENCIONES DE COMMITS

Se adopta el estándar **Conventional Commits**.

## 12.1. Formato

```text
<tipo>(<alcance opcional>): <descripción breve>

<cuerpo opcional>

<pie opcional>
```

## 12.2. Tipos admitidos

| Tipo | Uso |
|------|-----|
| `feat` | Nueva funcionalidad |
| `fix` | Corrección de defecto |
| `docs` | Cambios en documentación |
| `refactor` | Cambio de código sin alterar comportamiento |
| `test` | Incorporación o ajuste de pruebas |
| `chore` | Tareas de mantenimiento, dependencias, configuración |
| `style` | Cambios de formato que no afectan comportamiento |
| `perf` | Mejoras de rendimiento |

## 12.3. Reglas

1. La descripción se escribe en español, en minúsculas y en modo imperativo.
2. La descripción no supera los 72 caracteres.
3. El alcance opcional indica el módulo o área afectada: `feat(calculus): agregar integración por partes`.
4. Un commit no mezcla cambios no relacionados.
5. Los commits que rompen compatibilidad se marcan con `BREAKING CHANGE:` en el pie.

# 13. CONVENCIONES DE RAMAS

1. La rama principal es `main`.
2. Las ramas de trabajo usan el formato `<tipo>/<descripcion-breve>`:
   - `feat/integration-by-parts`
   - `fix/error-syntax-handling`
   - `docs/api-contract`
3. Las ramas de trabajo no se integran a `main` sin pasar por revisión.
4. Las ramas se eliminan tras su integración.

# 14. REVISIÓN ANTES DE INTEGRAR CÓDIGO

Antes de integrar código a `main`, debe cumplirse:

1. El código compila o se ejecuta sin errores.
2. `ruff` y `mypy` no reportan errores en backend.
3. `ESLint`, `Prettier` y `tsc --noEmit` no reportan errores en frontend.
4. Las pruebas de ME-011 pasan localmente.
5. La cobertura mínima definida en ME-011 se cumple.
6. El código cumple las convenciones de este documento.
7. Los archivos fuente nuevos incluyen la cabecera de copyright de la sección 11.
8. Las dependencias nuevas están registradas en `THIRD_PARTY_NOTICES.md`.
9. La documentación asociada está actualizada.
10. El `CHANGELOG.md` incluye la entrada correspondiente cuando aplique.

# 15. RIESGOS IDENTIFICADOS

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Inconsistencia de estilo entre archivos | Medio | `ruff` y `Prettier` aplicados obligatoriamente |
| Tipado débil que oculte errores | Medio | `mypy` estricto y `tsc --strict` |
| Commits que mezclan cambios no relacionados | Bajo | Conventional Commits y revisión previa |
| Documentación interna insuficiente | Bajo | Docstrings obligatorios en API pública |
| Dependencia de herramientas no disponibles | Bajo | Todas las herramientas adoptadas son gratuitas y de código abierto |
| Incorporación de dependencias GPL/AGPL por error | Alto | Procedimiento de verificación en la sección 10.3 y registro obligatorio en `THIRD_PARTY_NOTICES.md` |
| Falta de cabecera de copyright en archivos nuevos | Medio | Revisión previa a integración (sección 14) |
| Uso de código de terceros sin respetar su licencia | Alto | Prohibición explícita en la sección 11.2 y revisión legal en ME-007 |

# 16. DECISIONES PENDIENTES

1. Configuración exacta de `ruff` y `mypy` (valores concretos en `pyproject.toml`).
2. Configuración exacta de `ESLint` y `Prettier`.
3. Definición del flujo de revisión en GitHub (pull requests, aprobaciones).
4. Definición de la política de fusión (squash, merge commit o rebase).
5. Incorporación de herramientas automáticas de verificación de licencias de dependencias en el flujo de integración continua.

# 17. CONTROL DE VERSIONES

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 0.1.0 | 10/11/2026 | Creación inicial de las convenciones de código (borrador). |
| 1.0.0 | 10/11/2026 | Aprobación formal de las convenciones de código. |
| 1.1.0 | 10/11/2026 | Incorporación de la sección 11 (política de licencias en el código fuente); ampliación de la sección 10 con la subsección 10.3 (gestión de dependencias) y la prohibición explícita de GPL/AGPL; actualización de los riesgos y de las decisiones pendientes; ampliación de referencias cruzadas en el encabezado. |

# 18. ESTADO DEL DOCUMENTO

**Estado actual:** Aprobado.

Este documento ha sido revisado y aprobado por BoxStone y constituye la referencia oficial de convenciones de código de MathEngine.

Las modificaciones posteriores deberán registrarse en el control de versiones y en `CHANGELOG.md`.

---

**BOXSTONE**
Titular y responsable del proyecto MathEngine.

© 2026 BoxStone. Todos los derechos reservados.