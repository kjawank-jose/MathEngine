# BOXSTONE
# CHANGELOG — MathEngine

**Proyecto:** MathEngine
**Titular:** BoxStone
**Identificador técnico:** kjwank

© 2026 BoxStone. Todos los derechos reservados.

Este archivo registra cronológicamente las modificaciones, aprobaciones y avances documentales realizados en MathEngine.

Se utiliza versionado semántico (MAJOR.MINOR.PATCH) para los documentos y componentes que lo requieran.

**Convención de estados:**

- `0.x.y` — Borrador / en revisión.
- `1.0.0` — Aprobado formalmente.
- `1.x.y` — Aprobado con modificaciones posteriores.

**Nota sobre la numeración:** Los códigos ME-XXX identifican documentos según el plan documental aprobado, no según el orden cronológico de creación. Por ese motivo, un documento con código menor puede haberse creado después de uno con código mayor.

---

## [Entorno de desarrollo — Backend] — 2026-11-11

### Configurado

- Creación del entorno virtual del backend (`backend/.venv`) con Python 3.14.3.
- Creación de `backend/requirements.txt` con versiones fijadas compatibles con Python 3.14.
- Instalación exitosa de las dependencias del backend: FastAPI, Uvicorn, Pydantic, SymPy, NumPy, SciPy, mpmath, Pint, Matplotlib, OpenCV, ruff, mypy, pytest y pytest-cov.

### Ajustes técnicos

- **Pydantic**: se actualizó de la versión inicialmente prevista (2.10.6) a 2.14.3 para resolver la incompatibilidad de `pydantic-core` (compilado con PyO3 0.22) con Python 3.14. La versión 2.13+ publica wheels precompilados para Python 3.14.
- **FastAPI**: se actualizó de 0.115.12 a 0.162.4 para garantizar compatibilidad con Pydantic 2.14.3.
- **pydantic-settings**: se actualizó de 2.7.1 a 2.16.2 por la misma razón.

### Estado

- Entorno del backend listo para iniciar la implementación.
- Fecha de configuración: 11 de noviembre de 2026.

## [ESTADO_PROYECTO v1.4.0] — 2026-11-10

### Aprobado

- Actualización del estado del proyecto de la versión 1.3.0 a la 1.4.0.
- Incorporación de la licencia propietaria y del inventario de avisos de terceros en la sección 2 (documentos de gestión).
- Actualización de las versiones de ME-001 (v1.3.0), ME-007 (v0.2.0), ME-010 (v1.1.0), ME-012 (v1.1.0) y ME-013 (v1.1.0).
- Incorporación de la sección 3.4 (licencia y propiedad intelectual).
- Actualización de las actividades completadas con la licencia, los avisos de terceros, el README y el CONTRIBUTING.
- Actualización de las actividades pendientes con la verificación de la licencia del modelo OCR.
- Declaración de la fase documental como cerrada.

### Estado

- Documento `docs/ESTADO_PROYECTO.md` vigente.
- Versión aprobada: 1.4.0.
- Fecha de actualización: 10 de noviembre de 2026.

## [ME-010 v1.1.0] — 2026-11-10

### Aprobado

- Actualización de la norma de validación matemática de la versión 1.0.0 a la 1.1.0.
- Incorporación de la sección 12 (política de licencias aplicada al código de validación), con cabecera de copyright obligatoria, reglas para código de terceros y prohibición de exponer el código.
- Ampliación de la sección 11 (prohibiciones) con las prohibiciones sobre licencias.
- Actualización de los riesgos identificados (sección 14) con los riesgos de licencias.
- Actualización de las decisiones pendientes (sección 15).
- Ampliación de referencias cruzadas en el encabezado.

### Estado

- Documento `docs/VALIDACION_MATEMATICA.md` aprobado.
- Versión aprobada: 1.1.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [CONTRIBUTING v1.0.0] — 2026-11-10

### Aprobado

- Creación del archivo `CONTRIBUTING.md` con la guía de contribución del proyecto.
- Incorporación del Acuerdo de Cesión de Derechos (CLA) como requisito obligatorio para contribuir.
- Definición de los requisitos previos para contribuir.
- Referencia a las convenciones de código (ME-012).
- Definición de las convenciones de commits y ramas.
- Definición del proceso de contribución y de los criterios de aceptación de pull requests.
- Definición de la política sobre dependencias de terceros (prohibición de GPL/AGPL).
- Definición de la política sobre documentación.
- Establecimiento de las reglas de propiedad intelectual y conducta.

### Estado

- Documento `CONTRIBUTING.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [README v1.0.0] — 2026-11-10

### Aprobado

- Creación del archivo `README.md` con la descripción general del proyecto, el stack técnico, la estructura de carpetas, el índice de documentación, los requisitos, las instrucciones de contribución, la licencia propietaria y las advertencias generales.

### Estado

- Documento `README.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-012 v1.1.0] — 2026-11-10

### Aprobado

- Actualización de las convenciones de código de la versión 1.0.0 a la 1.1.0.
- Incorporación de la sección 11 (política de licencias en el código fuente), con cabeceras obligatorias de copyright y reglas para archivos nuevos.
- Ampliación de la sección 10 con la subsección 10.3 (gestión de dependencias), incluyendo la prohibición explícita de licencias GPL/AGPL.
- Actualización de los riesgos identificados (sección 15) con los riesgos de licencias.
- Actualización de las decisiones pendientes (sección 16) con la verificación automática de licencias.
- Ampliación de referencias cruzadas en el encabezado.

### Estado

- Documento `docs/CONVENCIONES_CODIGO.md` aprobado.
- Versión aprobada: 1.1.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-013 v1.1.0] — 2026-11-10

### Aprobado

- Actualización de la estrategia de ejecución de la versión 1.0.0 a la 1.1.0.
- Incorporación de la subsección 6.3 (relación con la licencia propietaria).
- Actualización de la sección 10 (límites) para exigir el cumplimiento de la licencia propietaria en toda distribución.
- Actualización de la sección 11 (riesgos) con el riesgo de distribuir binarios sin `LICENSE` o sin `THIRD_PARTY_NOTICES.md`.
- Actualización de la sección 12 con las decisiones resueltas (licencia y documentos previos).
- Ampliación de referencias cruzadas en el encabezado.

### Estado

- Documento `docs/ESTRATEGIA_EJECUCION.md` aprobado.
- Versión aprobada: 1.1.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-007 v0.2.0] — 2026-11-10

### Aprobado

- Actualización de la arquitectura técnica de la versión 0.1.0 a la 0.2.0.
- Formalización de la licencia propietaria en la sección 7.
- Incorporación de las subsecciones 7.2 (licencia del software), 7.3 (dependencias de terceros) y 7.4 (procedimiento para nuevas dependencias).
- Remisión de la arquitectura de ejecución (sección 8) a ME-013.
- Incorporación del criterio de cumplimiento de licencias en los principios arquitectónicos (sección 2) y en los criterios de calidad (sección 12).
- Actualización de la sección 13 con las decisiones resueltas.
- Ampliación de referencias cruzadas en el encabezado.

### Estado

- Documento `docs/ARQUITECTURA.md` aprobado.
- Versión aprobada: 0.2.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-001 v1.3.0] — 2026-11-10

### Aprobado

- Actualización del anteproyecto de la versión 1.2.0 a la 1.3.0.
- Formalización de la licencia propietaria en la sección 12.
- Incorporación de las subsecciones 12.2 (licencia del software), 12.3 (dependencias de terceros) y 12.4 (reserva de derechos).
- Actualización de la sección 16 con `LICENSE` y `THIRD_PARTY_NOTICES.md` como documentos aprobados.
- Ampliación de referencias cruzadas en el encabezado.
- Actualización de la sección 8.3 (procesamiento de imágenes) para incluir la verificación de licencia del modelo OCR.

### Estado

- Documento `docs/ANTEPROYECTO.md` aprobado.
- Versión aprobada: 1.3.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [THIRD_PARTY_NOTICES v1.0.0] — 2026-11-10

### Aprobado

- Creación del archivo `THIRD_PARTY_NOTICES.md` con el inventario inicial de dependencias de MathEngine.
- Documentación de las licencias del backend (Python, FastAPI, SymPy, NumPy, SciPy, mpmath, Pint, Matplotlib, OpenCV, pix2tex).
- Documentación de las licencias del frontend (React, TypeScript, Vite, KaTeX, Plotly.js, Tailwind CSS, TanStack Query, Recharts).
- Documentación de las licencias de las bases de datos (SQLite, PostgreSQL).
- Documentación de las licencias de las herramientas de desarrollo (ruff, mypy, pytest, ESLint, Prettier, Vitest, Git).
- Declaración de compatibilidad de todas las dependencias con la licencia propietaria.
- Establecimiento del procedimiento para incorporar nuevas dependencias.

### Estado

- Documento `THIRD_PARTY_NOTICES.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [LICENSE v1.0.0] — 2026-11-10

### Aprobado

- Creación del archivo `LICENSE` con la licencia propietaria de MathEngine.
- Establecimiento de la titularidad exclusiva de BoxStone sobre el Software.
- Definición de la concesión de uso limitada, no exclusiva, no transferible y revocable.
- Definición de las restricciones de uso, copia, modificación, distribución e ingeniería inversa.
- Establecimiento de la compatibilidad con dependencias de licencias permisivas (MIT, BSD, Apache 2.0, PSF).
- Prohibición de incorporar dependencias GPL, AGPL u otras licencias copyleft.
- Definición de las condiciones de contribución mediante cesión de derechos.
- Establecimiento de la legislación aplicable (República del Perú).

### Estado

- Documento `LICENSE` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-002 v1.1.0] — 2026-11-10

### Aprobado

- Actualización del diseño general y diagramas de la versión 1.0.0 a la 1.1.0.
- Remisión de la sección 8 (ejecución multiplataforma) a ME-013, con nota de que la decisión ya fue resuelta.
- Remisión de la arquitectura conceptual (sección 2) y de los principios de diseño (sección 7) a ME-007.
- Unificación del estado del documento a Aprobado.
- Actualización de referencias cruzadas en el encabezado (ME-007 y ME-013).
- Reorganización del control de versiones (sección 10).

### Estado

- Documento `docs/DIAGRAMAS.md` aprobado.
- Versión aprobada: 1.1.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-005 v0.2.0] — 2026-11-10

### Aprobado

- Actualización del diseño funcional de la versión 0.1.0 a la 0.2.0.
- Remisión de la estructura de intercambio de datos (sección 6) a ME-009.
- Remisión de los estados de procesamiento (sección 7) a ME-009 y ME-010.
- Remisión de la gestión de errores (sección 8) a ME-010, con la tabla de correspondencia de códigos oficiales.
- Ampliación de referencias cruzadas en el encabezado (ME-007 a ME-013).
- Actualización de la sección 11 con el estado de cada decisión pendiente (resueltas vs. pendientes).
- Unificación del estado del documento a Aprobado.

### Estado

- Documento `docs/DISENO_FUNCIONAL.md` aprobado.
- Versión aprobada: 0.2.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-004 v0.2.0] — 2026-11-10

### Aprobado

- Actualización de los casos de uso de la versión 0.1.0 a la 0.2.0.
- Corrección del typo en la sección 10 (punto 11): "Vali Bdar" → "Validar".
- Incorporación de la columna "Etapa" en el catálogo de actores y de casos de uso.
- Nota explícita sobre Docente y Administrador como funcionalidad de Etapa 2+.
- Actualización de la sección 11 con el estado de cada decisión pendiente (resueltas vs. pendientes).
- Ampliación de referencias cruzadas en el encabezado.
- Unificación del estado del documento a Aprobado.

### Estado

- Documento `docs/CASOS_DE_USO.md` aprobado.
- Versión aprobada: 0.2.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-003 v0.2.0] — 2026-11-10

### Aprobado

- Actualización de la especificación de requisitos de la versión 0.1.0 a la 0.2.0.
- Remisión de RNF-029 (compatibilidad de ejecución) a ME-013.
- Actualización de la sección 11 con el estado de cada aspecto pendiente (resueltos vs. pendientes).
- Ampliación de la trazabilidad documental (sección 10) con las referencias ME-004 a ME-013.
- Actualización de referencias cruzadas en el encabezado.
- Unificación del estado del documento a Aprobado.

### Estado

- Documento `docs/REQUERIMIENTOS.md` aprobado.
- Versión aprobada: 0.2.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-001 v1.2.0] — 2026-11-10

### Aprobado

- Actualización del anteproyecto de la versión 1.1.0 a la 1.2.0.
- Reemplazo de la sección 5 (módulos) por referencia a ME-006 para eliminar duplicación y alinear códigos ME-Mxx.
- Remisión de los requisitos funcionales y no funcionales a ME-003.
- Remisión de la arquitectura a ME-007 y ME-008.
- Remisión de la distribución y del alcance sin conexión a ME-013.
- Remisión de la seguridad y las pruebas a ME-010 y ME-011.
- Actualización de la sección 16 con la lista real de documentos (ME-001 a ME-016).
- Unificación del estado del documento a Aprobado.
- Actualización de referencias cruzadas en el encabezado.

### Estado

- Documento `docs/ANTEPROYECTO.md` aprobado.
- Versión aprobada: 1.2.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-012 v1.0.0] — 2026-11-10

### Aprobado

- Aprobación formal de las convenciones de código y estilo (`docs/CONVENCIONES_CODIGO.md`).
- Definición de las convenciones de nomenclatura en Python y TypeScript.
- Definición de las convenciones de organización de archivos y módulos.
- Definición de las reglas de tipado estático (`mypy` estricto, `tsc --strict`).
- Definición de las convenciones de manejo de errores.
- Definición de las convenciones de documentación interna del código.
- Adopción de `ruff` + `mypy` en backend y `ESLint` + `Prettier` + `tsc --noEmit` en frontend.
- Adopción de Conventional Commits y del formato de ramas por tipo.
- Definición de las reglas de revisión antes de integrar código.

### Estado

- Documento `docs/CONVENCIONES_CODIGO.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-011 v1.0.0] — 2026-11-10

### Aprobado

- Aprobación formal de la política de pruebas y validación matemática (`docs/POLITICA_PRUEBAS.md`).
- Definición de los niveles de prueba: unitarias, integración, contrato, frontend y extremo a extremo (futuro).
- Definición de los tipos de prueba matemática: resultado correcto, entrada inválida, caso límite, trazabilidad y regresión.
- Definición de los criterios mínimos por módulo.
- Catálogo inicial de casos de referencia para la Etapa 1 (álgebra, cálculo diferencial, cálculo integral y álgebra lineal).
- Definición de la integración con ME-010 y ME-009.
- Adopción de `pytest` + `pytest-cov` en backend y `Vitest` en frontend.
- Definición de módulo terminado.

### Estado

- Documento `docs/POLITICA_PRUEBAS.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-013 v1.0.0] — 2026-11-10

### Aprobado

- Aprobación formal de la estrategia de ejecución en PC y dispositivos móviles (`docs/ESTRATEGIA_EJECUCION.md`).
- Adopción de la modalidad principal: backend local en PC y frontend PWA.
- Definición del alcance del funcionamiento sin conexión.
- Definición de la estrategia de distribución e instalación.
- Definición del mecanismo de comunicación entre frontend y backend.
- Definición de requisitos mínimos orientativos de hardware.
- Incorporación del objetivo futuro de ejecución autónoma en dispositivos móviles (sección 10.1).
- Ajuste del alcance del funcionamiento sin conexión: el sistema no requiere Internet, pero en la Etapa 1 el móvil requiere el backend local en la misma red.

### Estado

- Documento `docs/ESTRATEGIA_EJECUCION.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-010 v1.0.0] — 2026-11-10

### Aprobado

- Aprobación formal de la norma de validación matemática y seguridad de entrada (`docs/VALIDACION_MATEMATICA.md`).
- Definición del modelo de validación en capas.
- Definición de reglas de parseo controlado y listas blancas de símbolos, funciones y operaciones.
- Definición del control de recursos mediante límites de tiempo y memoria.
- Definición de la clasificación uniforme de errores.
- Definición de las reglas de verificación y trazabilidad.

### Estado

- Documento `docs/VALIDACION_MATEMATICA.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-009 v1.0.0] — 2026-11-10

### Aprobado

- Aprobación formal del contrato de API (`docs/CONTRATO_API.md`).
- Definición de la estructura uniforme de respuesta: `ok`, `data`, `error`, `warnings`, `trace_id`.
- Definición de los códigos de estado HTTP y su correspondencia con ME-010.
- Catálogo de endpoints de la Etapa 1: estado, álgebra, cálculo y álgebra lineal.
- Definición de las reglas de versionado de la API.
- Definición de la integración con el historial (ME-T03).
- Definición de las reglas de seguridad y CORS.
- Incorporación de la cláusula de licencia propietaria en la sección 11.2.

### Estado

- Documento `docs/CONTRATO_API.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-008 v1.0.0] — 2026-11-10

### Aprobado

- Aprobación formal de la estructura oficial del proyecto (`docs/ESTRUCTURA.md`).
- Definición de la estructura de la raíz, del backend y del frontend.
- Correspondencia entre los módulos de ME-006 y las carpetas de `engines`.
- Definición de convenciones de nombres y archivos excluidos del control de versiones.
- Resolución del duplicado del anteproyecto: se conserva un único `ANTEPROYECTO.md`.

### Estado

- Documento `docs/ESTRUCTURA.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-007 v0.1.0] — 2026-11-10

### Aprobado

- Aprobación de la arquitectura técnica detallada.
- Definición de las cuatro capas arquitectónicas.
- Identificación de tecnologías candidatas.
- Evaluación de alternativas de ejecución en PC y dispositivos móviles.
- Definición preliminar de almacenamiento, comunicación y seguridad.

## [ME-006 v0.2.0] — 2026-11-10

### Aprobado

- Aprobación del catálogo de módulos matemáticos y científicos.
- Catálogo de 24 módulos matemáticos y científicos.
- Incorporación de ME-T05: Biblioteca de problemas resueltos.
- Incorporación de ME-T06: Laboratorio de simulación y experimentación matemática.
- Enfoque prioritario en aplicaciones de ingeniería.
- Política de almacenamiento eficiente.

## [ME-005 v0.1.0] — 2026-11-10

### Aprobado

- Aprobación del diseño funcional y especificación detallada de módulos.
- Definición de los cinco grupos funcionales.
- Establecimiento del flujo común de procesamiento y validación.
- Definición de entradas, salidas, estados y gestión de errores.
- Incorporación de la estructura funcional de los módulos principales.

## [ME-004 v0.1.0] — 2026-11-10

### Aprobado

- Aprobación formal de casos de uso y diagramas de interacción.
- Incorporación de la validación inmediata de entradas antes de ejecutar operaciones matemáticas.
- Definición de los flujos de resolución, visualización, biblioteca de problemas y simulación.

## [ME-003 v0.1.0] — 2026-11-10

### Aprobado

- Aprobación formal de la especificación de requisitos.
- Definición de 38 requisitos funcionales.
- Definición de 29 requisitos no funcionales.
- Incorporación de requisitos de calidad para problemas aplicados.
- Definición de criterios de aceptación y trazabilidad.

## [ME-002 v1.0.0] — 2026-11-10

### Elaborado — Borrador técnico

- Elaboración del diseño general y diagramas de MathEngine.
- Traslado del documento a `docs/DIAGRAMAS.md`.
- Verificación de integridad del documento trasladado.

### Estado

- Pendiente de revisión, complementación y aprobación formal.

## [ME-001 v1.1.0] — 2026-11-10

### Aprobado

- Actualización del anteproyecto desde la versión 1.0.0 a la versión 1.1.0.
- Incorporación de la identidad institucional BoxStone.
- Incorporación de la convención de identificadores técnicos kjwank.
- Establecimiento de la política de derechos reservados.
- Incorporación de convenciones de nombres para base de datos, API y paquete Python.
- Incorporación de la política de costos y autorización previa de servicios comerciales.
- Definición de criterios para documentar licencias de terceros.
- Actualización de tecnologías, arquitectura preliminar, seguridad y confiabilidad.
- Aprobación formal del anteproyecto por el titular del proyecto.

### Estado

- Documento `docs/ANTEPROYECTO.md` aprobado.
- Versión aprobada: 1.1.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-001 v1.0.0] — 2026-11-10

### Inicial

- Creación del anteproyecto ME-001.
- Definición inicial de objetivos y alcance.
- Identificación de módulos matemáticos.
- Definición inicial de requisitos funcionales y no funcionales.
- Selección preliminar de tecnologías.
- Definición de arquitectura conceptual.
- Establecimiento de la política inicial de desarrollo gratuito y local.

## [Proyecto v0.1.0] — 2026-11-10

### Inicial

- Creación de la carpeta principal `D:\MathEngine`.
- Inicialización del repositorio Git local.
- Creación de la estructura inicial de carpetas (`backend/`, `frontend/`, `docs/`).
- Creación de `README.md`, `CONTRIBUTING.md`, `LICENSE` y `.gitignore`.

---

**BOXSTONE — MathEngine**

© 2026 BoxStone. Todos los derechos reservados.