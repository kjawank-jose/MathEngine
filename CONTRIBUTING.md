# BOXSTONE
# GUÍA DE CONTRIBUCIÓN
## MathEngine — Plataforma de resolución matemática y científica para ingeniería

**Titular del proyecto:** BoxStone
**Identificador técnico:** kjwank
**Versión del documento:** 1.0.0
**Fecha:** 10 de noviembre de 2026

© 2026 BoxStone. Todos los derechos reservados.

---

# 1. PROPÓSITO

Este documento establece las reglas y el procedimiento para contribuir al proyecto MathEngine.

Su finalidad es asegurar que todas las contribuciones:

1. Sean compatibles con la licencia propietaria del producto.
2. Respeten las convenciones de código del proyecto.
3. Mantengan la coherencia técnica y documental.
4. Preserven los derechos de titularidad de BoxStone.

**Aviso importante:** MathEngine es un proyecto de **licencia propietaria**. La contribución al proyecto no otorga al contribuyente ningún derecho de propiedad sobre el Software ni sobre las contribuciones realizadas. Toda contribución requiere la aceptación previa del acuerdo de cesión de derechos establecido en la sección 3.

# 2. ALCANCE

Este documento comprende:

- Los requisitos previos para contribuir.
- El acuerdo de cesión de derechos (CLA).
- Las convenciones de código y estilo aplicables.
- Las convenciones de commits y ramas.
- El proceso de revisión e integración.
- La política sobre dependencias de terceros.
- La política sobre documentación.
- El canal de contacto para consultas.

No comprende:

- Los términos legales completos de la licencia (documento `LICENSE`).
- Las convenciones detalladas de código (documento `docs/CONVENCIONES_CODIGO.md` — ME-012).
- El contrato de API (documento `docs/CONTRATO_API.md` — ME-009).
- La política de pruebas (documento `docs/POLITICA_PRUEBAS.md` — ME-011).

# 3. ACUERDO DE CESIÓN DE DERECHOS (CLA)

## 3.1. Requisito obligatorio

Toda persona que desee contribuir a MathEngine deberá aceptar previamente el presente **Acuerdo de Cesión de Derechos (Contributor License Agreement, CLA)**.

Sin la aceptación de este acuerdo, ninguna contribución podrá ser incorporada al proyecto.

## 3.2. Contenido del acuerdo

Al aceptar este acuerdo, el contribuyente declara y acepta que:

1. **Titularidad de la contribución.** Es el autor original de la contribución o tiene derecho suficiente para cederla.

2. **Cesión de derechos.** Cede a BoxStone, de forma irrevocable, permanente y mundial, todos los derechos patrimoniales de autor sobre su contribución, incluyendo el derecho de reproducción, distribución, modificación, comunicación pública y transformación.

3. **Derecho de relicenciamiento.** BoxStone podrá utilizar, modificar, relicenciar, sublicenciar, distribuir y explotar comercialmente la contribución, sin limitación alguna y sin obligación de compensación económica al contribuyente.

4. **Renuncia a reclamos.** El contribuyente renuncia a cualquier reclamo presente o futuro sobre la contribución cedida, salvo el reconocimiento moral de autoría cuando corresponda.

5. **Garantía de originalidad.** El contribuyente garantiza que su contribución no infringe derechos de terceros y que no incorpora código con licencias incompatibles con la licencia propietaria del proyecto.

6. **Sin obligación de aceptación.** BoxStone no está obligado a aceptar, integrar o mantener ninguna contribución.

7. **Legislación aplicable.** Este acuerdo se rige por las leyes de la República del Perú.

## 3.3. Cómo aceptar el acuerdo

La aceptación del acuerdo se realizará mediante:

- La firma del documento de CLA que BoxStone proporcionará al contribuyente, o
- La declaración explícita en el primer pull request, indicando: *"Acepto el Acuerdo de Cesión de Derechos de MathEngine en su totalidad."*

BoxStone se reserva el derecho de solicitar la firma formal del documento en cualquier momento.

# 4. REQUISITOS PREVIOS PARA CONTRIBUIR

Antes de realizar una contribución, el contribuyente deberá:

1. Haber leído la documentación oficial del proyecto, en particular:
   - `docs/ANTEPROYECTO.md` (ME-001)
   - `docs/ARQUITECTURA.md` (ME-007)
   - `docs/ESTRUCTURA.md` (ME-008)
   - `docs/CONVENCIONES_CODIGO.md` (ME-012)
   - `docs/POLITICA_PRUEBAS.md` (ME-011)

2. Haber aceptado el acuerdo de cesión de derechos (sección 3).

3. Conocer las convenciones de código del proyecto (sección 5).

4. Conocer las convenciones de commits y ramas (sección 6).

5. Respetar la política de dependencias (sección 8).

# 5. CONVENCIONES DE CÓDIGO

Todas las contribuciones deberán cumplir las convenciones establecidas en `docs/CONVENCIONES_CODIGO.md` (ME-012).

## 5.1. Resumen de reglas principales

| Aspecto | Regla |
|---------|-------|
| Nomenclatura Python | `snake_case` para archivos, funciones y variables; `PascalCase` para clases |
| Nomenclatura TypeScript | `camelCase` para funciones y variables; `PascalCase` para componentes y tipos |
| Tipado | `mypy` estricto en backend; `tsc --strict` en frontend |
| Formato | `ruff` en backend; `Prettier` en frontend |
| Linting | `ruff` en backend; `ESLint` en frontend |
| Cabecera de copyright | Obligatoria en todo archivo fuente nuevo (ver ME-012, sección 11) |
| Idioma | Identificadores en inglés; comentarios y mensajes al usuario en español |

## 5.2. Verificación previa a la contribución

Antes de enviar una contribución, el contribuyente deberá verificar que:

1. El código compila o se ejecuta sin errores.
2. `ruff` y `mypy` no reportan errores en backend.
3. `ESLint`, `Prettier` y `tsc --noEmit` no reportan errores en frontend.
4. Las pruebas de `docs/POLITICA_PRUEBAS.md` (ME-011) pasan localmente.
5. La cobertura mínima definida en ME-011 se cumple.
6. Los archivos fuente nuevos incluyen la cabecera de copyright.
7. Las dependencias nuevas están registradas en `THIRD_PARTY_NOTICES.md`.

# 6. CONVENCIONES DE COMMITS Y RAMAS

## 6.1. Commits

Se adopta el estándar **Conventional Commits**, conforme a `docs/CONVENCIONES_CODIGO.md` (ME-012), sección 12.

### Formato

```text
<tipo>(<alcance opcional>): <descripción breve>

<cuerpo opcional>

<pie opcional>
```

### Tipos admitidos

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

### Reglas

1. La descripción se escribe en español, en minúsculas y en modo imperativo.
2. La descripción no supera los 72 caracteres.
3. El alcance opcional indica el módulo o área afectada: `feat(calculus): agregar integración por partes`.
4. Un commit no mezcla cambios no relacionados.
5. Los commits que rompen compatibilidad se marcan con `BREAKING CHANGE:` en el pie.

## 6.2. Ramas

1. La rama principal es `main`.
2. Las ramas de trabajo usan el formato `<tipo>/<descripcion-breve>`:
   - `feat/integration-by-parts`
   - `fix/error-syntax-handling`
   - `docs/api-contract`
3. Las ramas de trabajo no se integran a `main` sin pasar por revisión.
4. Las ramas se eliminan tras su integración.

# 7. PROCESO DE CONTRIBUCIÓN

## 7.1. Flujo general

1. **Aceptar el CLA** (sección 3).
2. **Verificar los requisitos previos** (sección 4).
3. **Crear una rama de trabajo** a partir de `main` con la convención establecida (sección 6.2).
4. **Realizar los cambios** respetando las convenciones de código (sección 5).
5. **Ejecutar las verificaciones locales** (sección 5.2).
6. **Registrar los cambios** en el `CHANGELOG.md` cuando corresponda.
7. **Enviar un pull request** con una descripción clara del cambio.
8. **Responder a la revisión** del Titular o de los revisores designados.
9. **Esperar la aprobación e integración** por parte de BoxStone.

## 7.2. Contenido del pull request

Todo pull request deberá incluir:

1. **Título** en formato Conventional Commits.
2. **Descripción** del cambio y su motivación.
3. **Referencia** al requisito, caso de uso o documento afectado.
4. **Evidencia de pruebas** (capturas, resultados de `pytest`, etc.).
5. **Declaración del CLA** (si es la primera contribución).
6. **Checklist** de verificación previa completado.

## 7.3. Criterios de aceptación de un pull request

Un pull request podrá ser integrado cuando:

1. Cumpla las convenciones de código.
2. Pase todas las pruebas locales y de integración continua.
3. No introduzca dependencias incompatibles con la licencia propietaria.
4. No infrinja derechos de terceros.
5. La documentación asociada esté actualizada.
6. El `CHANGELOG.md` incluya la entrada correspondiente.
7. BoxStone o el revisor designado lo apruebe.

BoxStone se reserva el derecho de rechazar cualquier pull request sin obligación de justificación.

# 8. POLÍTICA SOBRE DEPENDENCIAS DE TERCEROS

## 8.1. Regla general

Toda nueva dependencia incorporada al proyecto deberá cumplir lo siguiente:

1. Tener una licencia **permisiva**: MIT, BSD, Apache 2.0, PSF o dominio público.
2. Ser **compatible** con la licencia propietaria del producto.
3. Estar **registrada** en `THIRD_PARTY_NOTICES.md`.
4. Estar **justificada** técnicamente.

## 8.2. Dependencias prohibidas

Queda **expresamente prohibido** incorporar dependencias con licencia **GPL, AGPL u otra licencia copyleft** que obligue a liberar el código fuente de MathEngine, salvo autorización expresa y documentada de BoxStone.

## 8.3. Procedimiento para nuevas dependencias

Antes de incorporar una nueva dependencia, el contribuyente deberá:

1. Verificar su licencia en el repositorio oficial o en el registro del paquete.
2. Confirmar que es una licencia permisiva.
3. Registrar la dependencia en `THIRD_PARTY_NOTICES.md` con su licencia y su compatibilidad.
4. Actualizar la versión del documento y registrar el cambio en `CHANGELOG.md`.
5. Declarar la justificación técnica de la dependencia en el pull request.

# 9. POLÍTICA SOBRE DOCUMENTACIÓN

## 9.1. Documentación obligatoria

Toda contribución que afecte el comportamiento del sistema deberá actualizar la documentación correspondiente:

- `docs/CONTRATO_API.md` (ME-009) si afecta endpoints o formatos de respuesta.
- `docs/VALIDACION_MATEMATICA.md` (ME-010) si afecta validación o seguridad.
- `docs/POLITICA_PRUEBAS.md` (ME-011) si afecta pruebas.
- `docs/CONVENCIONES_CODIGO.md` (ME-012) si afecta convenciones.
- `docs/ESTRUCTURA.md` (ME-008) si afecta la estructura del proyecto.
- `docs/ESTADO_PROYECTO.md` si afecta el estado general.
- `CHANGELOG.md` en todos los casos.

## 9.2. Estilo de la documentación

La documentación deberá:

1. Estar en español peruano.
2. Usar formato Markdown.
3. Mantener el estilo y la estructura de los documentos existentes.
4. Incluir control de versiones cuando corresponda.
5. Ser clara, concisa y trazable.

# 10. PROPIEDAD INTELECTUAL

## 10.1. Titularidad

Todas las contribuciones aceptadas pasan a ser propiedad exclusiva de BoxStone, conforme al acuerdo de cesión de derechos (sección 3).

## 10.2. Reconocimiento de autoría

BoxStone podrá reconocer la autoría moral de las contribuciones en el `CHANGELOG.md` o en los créditos del proyecto, sin que ello implique derecho patrimonial alguno.

## 10.3. Prohibición de atribución indebida

El contribuyente no podrá atribuirse la titularidad del Software ni de las contribuciones cedidas.

# 11. CONDUCTA

Se espera de todos los contribuyentes:

1. Un trato respetuoso y profesional.
2. La disposición a recibir y dar retroalimentación constructiva.
3. El respeto por las decisiones técnicas y de producto adoptadas por BoxStone.
4. La confidencialidad sobre información interna del proyecto que no sea pública.

BoxStone se reserva el derecho de rechazar contribuciones o de excluir a contribuyentes que incumplan estas normas.

# 12. CONTACTO

Para consultas relacionadas con contribuciones, licencias, cesión de derechos o cualquier otro aspecto del proyecto:

**Titular:** BoxStone
**Proyecto:** MathEngine
**Identificador técnico:** kjwank

# 13. CONTROL DE VERSIONES

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 1.0.0 | 10/11/2026 | Creación de la guía de contribución con el acuerdo de cesión de derechos, las convenciones de código, las convenciones de commits y ramas, el proceso de contribución, la política sobre dependencias y la política sobre documentación. |

# 14. ESTADO DEL DOCUMENTO

**Estado actual:** Aprobado.

Este documento ha sido revisado y aprobado por BoxStone y constituye la referencia oficial para contribuir a MathEngine.

Las modificaciones posteriores deberán registrarse en el control de versiones y en `CHANGELOG.md`.

---

**BOXSTONE**
Titular y responsable del proyecto MathEngine.

© 2026 BoxStone. Todos los derechos reservados.