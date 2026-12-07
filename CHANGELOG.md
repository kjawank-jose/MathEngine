## [Graficación de Series de Fourier v1.0.0] — 2026-12-06

### Aprobado

- Implementación de la extensión periódica de funciones en el motor de graficación (`plot.py`).
- Integración de Plotly en la página de Transformadas para comparar la función original con la serie truncada.
- Adición de un slider para seleccionar el número de términos (de 1 a 20).
- Soporte de curvas superpuestas (función original en azul, aproximación en rojo punteado).
- Corrección de variables de integración para la Serie de Fourier.

### Estado

- Módulo de Series de Fourier con gráficos interactivos funcional y verificado.
- Fecha: 06 de diciembre de 2026.

## [Módulo de Transformadas de Fourier v1.0.0] — 2026-12-06

### Aprobado

- Implementación del motor para Transformadas de Fourier directas e inversas (`fourier.py`).
- Implementación del cálculo manual de Series de Fourier para asegurar la correcta expansión en términos trigonométricos.
- Detección automática de la variable real en las expresiones (x, t, etc.).
- Endpoints REST `/transforms/fourier` y `/transforms/fourier_series`.
- Interfaz visual unificada con selectores para Laplace, Fourier y Series.
- Integración con el historial.

### Estado

- Módulo de Transformadas de Fourier y Series funcional y verificado.
- Fecha: 06 de diciembre de 2026.

## [Módulo de Transformadas de Laplace v1.0.0] — 2026-12-06

### Aprobado

- Implementación del motor simbólico para Transformadas de Laplace directas e inversas (`laplace.py`).
- Corrección del parser para permitir la variable `s` (frecuencia compleja).
- Generación de pasos explicativos con la definición de la integral.
- Endpoint REST `/transforms/laplace`.
- Creación de la página `TransformsPage.tsx` con selector de modo directo/inverso.
- Integración con el historial.

### Estado

- Módulo de Transformadas de Laplace funcional y verificado.
- Fecha: 06 de diciembre de 2026.

## [Módulo de Ecuaciones Diferenciales v1.0.0] — 2026-12-06

### Aprobado

- Implementación del motor simbólico para resolver EDOs (`solve_ode.py`).
- Clasificación automática del tipo de ecuación (orden, método de resolución).
- Endpoint REST `/differential_equations/solve`.
- Creación de la página `DifferentialEquationsPage.tsx` en el frontend.
- Integración con el historial y verificación de soluciones por sustitución.

### Estado

- Módulo de Ecuaciones Diferenciales funcional y verificado.
- Fecha: 06 de diciembre de 2026.

## [Graficación Interactiva v1.0.0] — 2026-12-05

### Aprobado

- Creación del endpoint `/calculus/plot` para generar puntos (x, y) con NumPy.
- Implementación del componente `GraphViewer.tsx` usando Plotly.js.
- Integración de la gráfica en la página de Cálculo con un botón interactivo.
- Manejo de valores asintóticos e infinitos (NaN) para evitar errores visuales.

### Estado

- Gráficas interactivas funcionales y verificadas.
- Fecha: 05 de diciembre de 2026.

## [Pasos en Sistemas de Ecuaciones v1.0.0] — 2026-12-04

### Aprobado

- Implementación de pasos detallados para resolver sistemas de ecuaciones (`solve_system.py`).
- Algoritmo propio de eliminación de Gauss-Jordan que muestra cada operación elemental de fila.
- Formateo de matrices aumentadas con línea divisoria en LaTeX.
- Corrección del conversor de LaTeX para permitir signos iguales y multiplicaciones implícitas.

### Estado

- Todos los módulos principales (Álgebra, Cálculo, Álgebra Lineal) cuentan con pasos reales.
- Fecha: 04 de diciembre de 2026.

## [Pasos en Ecuaciones v1.0.0] — 2026-12-04

### Aprobado

- Implementación de pasos detallados en el motor de resolución de ecuaciones (`solve.py`).
- Detección del grado del polinomio para adaptar el procedimiento (lineal o cuadrático).
- Generación de pasos con la fórmula general cuadrática y el cálculo del discriminante.
- Corrección del conversor de LaTeX para permitir el signo igual (`=`) y las multiplicaciones implícitas (ej. `5x`).

### Estado

- Módulo de resolución de ecuaciones con pasos reales funcional y verificado.
- Fecha: 04 de diciembre de 2026.

## [Pasos en Ecuaciones v1.0.0] — 2026-12-04

### Aprobado

- Implementación de pasos detallados en el motor de resolución de ecuaciones (`solve.py`).
- Detección del grado del polinomio para adaptar el procedimiento (lineal o cuadrático).
- Generación de pasos con la fórmula general cuadrática y el cálculo del discriminante.
- Corrección del conversor de LaTeX para permitir el signo igual (`=`).

### Estado

- Módulo de resolución de ecuaciones con pasos reales funcional y verificado.
- Fecha: 04 de diciembre de 2026.

## [Pasos en Factorización v1.0.0] — 2026-12-04

### Aprobado

- Implementación de pasos detallados en el motor de factorización (`factor.py`).
- Uso de `factor_list` de SymPy para extraer e identificar los factores individuales.
- Generación de pasos en LaTeX mostrando la identificación de cada factor y su producto final.

### Estado

- Módulo de factorización con pasos reales funcional y verificado.
- Fecha: 04 de diciembre de 2026.

## [Pasos en Derivadas v1.0.0] — 2026-12-04

### Aprobado

- Implementación de generación de pasos detallados en el motor de derivadas (`differentiate.py`).
- Recorrido del árbol de expresiones (AST) para identificar reglas de derivación: suma, potencia y múltiplo constante.
- Renderizado correcto de los pasos en LaTeX en la interfaz.

### Estado

- Módulo de cálculo diferencial con pasos reales funcional y verificado.
- Fecha: 04 de diciembre de 2026.

## [Conversor de LaTeX Avanzado v1.0.0] — 2026-12-04

### Aprobado

- Implementación de la limpieza de comandos MathLive (`\mathrm{d}`, `\int`, `\frac{d}{dx}`).
- Conversión exitosa de notación visual (integrales) a sintaxis compatible con `safe_parser`.
- Extracción automática del integrando e ignorado del diferencial (`dx`).

### Estado

- El editor visual MathLive permite calcular integrales y derivadas sin errores.
- Fecha: 04 de diciembre de 2026.

## [Integración de MathLive v1.0.0] — 2026-11-28

### Aprobado

- Integración exitosa de MathLive como editor visual de expresiones matemáticas.
- Implementación del conversor de LaTeX a sintaxis compatible con `safe_parser` (`latex-to-python.ts`).
- Corrección de la configuración del proxy en `vite.config.ts` (uso de `127.0.0.1`).
- Corrección del componente `MathEditor.tsx` (importación del motor de MathLive y control del teclado virtual).
- Flujo completo validado: Editor → Backend → Renderizado KaTeX con pasos y verificación.

### Estado

- Editor visual funcional en las páginas de Álgebra y Cálculo.
- Versión: 1.0.0.
- Fecha: 28 de noviembre de 2026.

## [Frontend + Pasos en Integrales v1.0.0] — 2026-11-18

### Aprobado

- Implementación completa del frontend con React + TypeScript + Vite.
- 3 páginas funcionales: Álgebra, Cálculo, Álgebra Lineal.
- Renderizado de LaTeX con KaTeX.
- Componentes reutilizables: MathInput, MathRender, ResultPanel, StepList, VerificationBadge, ErrorAlert.
- Cliente HTTP con manejo uniforme de errores (ME-009).
- Implementación de pasos detallados en integrales usando `manualintegrate`.
- 200 tests del backend siguen pasando.

### Pendiente

- Deduplicación de pasos en integrales (AlternativeRule).
- Pasos reales para álgebra, cálculo diferencial y álgebra lineal.
- Pruebas del frontend con Vitest.

### Estado

- Frontend funcional y usable.
- Backend con pasos reales en integrales.
- Fecha: 18 de noviembre de 2026.

## [Pasos Reales en Integrales v1.0.0] — 2026-11-18

### Aprobado

- Implementación de pasos detallados en el motor de integrales (`integrate.py`).
- Uso de `manualintegrate` y `integral_steps` de SymPy para generar el procedimiento paso a paso.
- Traducción de las reglas de integración (potencia, suma, constante, sustitución, partes) a texto legible en español.
- Verificación por derivación sigue funcionando correctamente.
- Fallback automático a `sp.integrate` cuando `manualintegrate` no puede resolver la integral.

### Pendiente

- Deduplicación de pasos cuando `AlternativeRule` genera múltiples alternativas.

### Estado

- Motor de integrales con pasos reales funcional y verificado.
- Versión: 1.0.0.
- Fecha: 18 de noviembre de 2026.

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

## [Módulo de Álgebra Lineal v1.0.0] — 2026-11-17

### Aprobado

- Implementación completa del módulo de álgebra lineal (ME-M06).
- Motor `determinant` con verificación por método alternativo (Berkowitz vs. Bareiss).
- Motor `inverse` con detección de matrices singulares y verificación por multiplicación.
- Motor `solve_system` con clasificación de soluciones y verificación por sustitución.
- 3 endpoints REST: `/linear_algebra/determinant`, `/linear_algebra/inverse`, `/linear_algebra/solve_system`.
- Modelos Pydantic de request/response en `schemas/linear_algebra.py`.
- 56 pruebas nuevas: 15 de `determinant`, 14 de `inverse`, 13 de `solve_system`, 14 de API.
- Cobertura del módulo: `determinant.py` (92.86%), `inverse.py` (91.67%), `solve_system.py` (92.73%), `routes_linear_algebra.py` (100%), `schemas/linear_algebra.py` (100%).

### Estado

- Módulo de álgebra lineal funcional y verificado.
- Versión: 1.0.0.
- Fecha: 17 de noviembre de 2026.

## [Tests v1.3.0] — 2026-11-17

### Aprobado

- Ampliación de la suite de pruebas con el módulo de álgebra lineal.
- 200 pruebas totales, todas exitosas (66 de álgebra + 43 de cálculo diferencial + 35 de cálculo integral + 56 de álgebra lineal).
- Cobertura global: 94.16% (requisito de ME-011: ≥ 80%).

### Estado

- Suite de pruebas completa para la Etapa A de ME-006.
- Versión: 1.3.0.
- Fecha: 17 de noviembre de 2026.

## [Módulo de Cálculo Integral v1.0.0] — 2026-11-13

### Aprobado

- Implementación completa del módulo de cálculo integral (ME-M03).
- Motor `integrate` (integral indefinida) con verificación por derivación.
- Motor `definite_integral` (integral definida) con verificación por primitiva.
- Soporte de integrales impropias con límites infinitos (`oo`, `-oo`).
- Soporte de intervalos con singularidades en los extremos.
- 2 endpoints REST: `/calculus/integrate`, `/calculus/definite_integral`.
- Ampliación de `schemas/calculus.py` con `IntegrateRequest`, `DefiniteIntegralRequest`, `IntegrateData`, `DefiniteIntegralData`.
- 37 pruebas nuevas: 12 de `integrate`, 14 de `definite_integral`, 11 nuevas de API.
- Cobertura del módulo: `integrate.py` (92.00%), `definite_integral.py` (86.96%), `routes_calculus.py` (100%), `schemas/calculus.py` (100%).

### Estado

- Módulo de cálculo integral funcional y verificado.
- Versión: 1.0.0.
- Fecha: 13 de noviembre de 2026.

## [Tests v1.2.0] — 2026-11-13

### Aprobado

- Ampliación de la suite de pruebas con el módulo de cálculo integral.
- 144 pruebas totales, todas exitosas (66 de álgebra + 43 de cálculo diferencial + 35 de cálculo integral).
- Cobertura global: 93.92% (requisito de ME-011: ≥ 80%).
- Cobertura por módulo: `router.py` (100%), `routes_algebra.py` (100%), `routes_calculus.py` (100%), `routes_health.py` (100%), `config.py` (100%), `errors.py` (95.52%), `expand.py` (88.46%), `factor.py` (91.67%), `simplify.py` (81.58%), `solve.py` (91.43%), `definite_integral.py` (86.96%), `differentiate.py` (91.43%), `integrate.py` (92.00%), `limit.py` (79.63%), `limits.py` (100%), `safe_parser.py` (95.45%), `main.py` (100%), `schemas/algebra.py` (100%), `schemas/calculus.py` (100%), `schemas/common.py` (100%).

### Estado

- Suite de pruebas de álgebra y cálculo completa.
- Versión: 1.2.0.
- Fecha: 13 de noviembre de 2026.

## [Módulo de Cálculo Diferencial v1.0.0] — 2026-11-13

### Aprobado

- Implementación completa del módulo de cálculo diferencial (ME-M02).
- Motor `differentiate` con verificación por integración.
- Motor `limit` con verificación por evaluación numérica.
- 2 endpoints REST: `/calculus/differentiate`, `/calculus/limit`.
- Modelos Pydantic de request/response en `schemas/calculus.py`.
- 43 pruebas nuevas: 16 de `differentiate`, 14 de `limit`, 13 de API.
- Cobertura del módulo: `differentiate.py` (91.43%), `limit.py` (79.63%), `routes_calculus.py` (100%), `schemas/calculus.py` (100%).

### Estado

- Módulo de cálculo diferencial funcional y verificado.
- Versión: 1.0.0.
- Fecha: 13 de noviembre de 2026.

## [Tests v1.1.0] — 2026-11-13

### Aprobado

- Ampliación de la suite de pruebas con el módulo de cálculo diferencial.
- 109 pruebas totales, todas exitosas (66 de álgebra + 43 de cálculo).
- Cobertura global: 94.11% (requisito de ME-011: ≥ 80%).

### Estado

- Suite de pruebas de álgebra y cálculo diferencial aprobada.
- Versión: 1.1.0.
- Fecha: 13 de noviembre de 2026.

## [Módulo de Álgebra v1.0.0] — 2026-11-11

### Aprobado

- Implementación completa del módulo de álgebra (ME-M01).
- Motor `simplify` con verificación por sustitución numérica.
- Motor `factor` con verificación por expansión.
- Motor `expand` con verificación por factorización.
- Motor `solve` con clasificación de soluciones y verificación por sustitución.
- Parser seguro `safe_parser` con validación en 3 capas y lista blanca.
- Control de recursos `limits` con `concurrent.futures` (multiplataforma).
- 4 endpoints REST: `/algebra/simplify`, `/algebra/factor`, `/algebra/expand`, `/algebra/solve`.
- Modelos Pydantic de request/response en `schemas/algebra.py`.
- Manejo uniforme de errores (dominio + validación Pydantic) conforme a ME-009.

### Estado

- Módulo de álgebra funcional y verificado manualmente.
- Fecha: 11 de noviembre de 2026.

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
- Incorporación de la sección 12 (política de licencias aplicada al código de validación).
- Ampliación de la sección 11 con las prohibiciones sobre licencias.
- Actualización de riesgos y decisiones pendientes.
- Ampliación de referencias cruzadas en el encabezado.

### Estado

- Documento `docs/VALIDACION_MATEMATICA.md` aprobado.
- Versión aprobada: 1.1.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [CONTRIBUTING v1.0.0] — 2026-11-10

### Aprobado

- Creación del archivo `CONTRIBUTING.md` con la guía de contribución.
- Incorporación del Acuerdo de Cesión de Derechos (CLA) como requisito obligatorio.
- Definición de requisitos previos, convenciones y proceso de contribución.
- Política sobre dependencias (prohibición de GPL/AGPL).
- Reglas de propiedad intelectual y conducta.

### Estado

- Documento `CONTRIBUTING.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [README v1.0.0] — 2026-11-10

### Aprobado

- Creación del archivo `README.md` con descripción general, stack técnico, estructura, índice de documentación, requisitos, instrucciones de contribución, licencia propietaria y advertencias.

### Estado

- Documento `README.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-012 v1.1.0] — 2026-11-10

### Aprobado

- Actualización de las convenciones de código de la versión 1.0.0 a la 1.1.0.
- Incorporación de la sección 11 (política de licencias en el código fuente).
- Ampliación de la sección 10 con la subsección 10.3 (gestión de dependencias).
- Actualización de riesgos y decisiones pendientes.
- Ampliación de referencias cruzadas en el encabezado.

### Estado

- Documento `docs/CONVENCIONES_CODIGO.md` aprobado.
- Versión aprobada: 1.1.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-013 v1.1.0] — 2026-11-10

### Aprobado

- Actualización de la estrategia de ejecución de la versión 1.0.0 a la 1.1.0.
- Incorporación de la subsección 6.3 (relación con la licencia propietaria).
- Actualización de la sección 10 (límites) y de la sección 11 (riesgos).
- Actualización de la sección 12 con decisiones resueltas.
- Ampliación de referencias cruzadas en el encabezado.

### Estado

- Documento `docs/ESTRATEGIA_EJECUCION.md` aprobado.
- Versión aprobada: 1.1.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-007 v0.2.0] — 2026-11-10

### Aprobado

- Actualización de la arquitectura técnica de la versión 0.1.0 a la 0.2.0.
- Formalización de la licencia propietaria en la sección 7.
- Incorporación de las subsecciones 7.2, 7.3 y 7.4.
- Remisión de la arquitectura de ejecución (sección 8) a ME-013.
- Incorporación del criterio de cumplimiento de licencias.
- Actualización de la sección 13 con decisiones resueltas.
- Ampliación de referencias cruzadas en el encabezado.

### Estado

- Documento `docs/ARQUITECTURA.md` aprobado.
- Versión aprobada: 0.2.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-001 v1.3.0] — 2026-11-10

### Aprobado

- Actualización del anteproyecto de la versión 1.2.0 a la 1.3.0.
- Formalización de la licencia propietaria en la sección 12.
- Incorporación de las subsecciones 12.2, 12.3 y 12.4.
- Actualización de la sección 16 con `LICENSE` y `THIRD_PARTY_NOTICES.md`.
- Ampliación de referencias cruzadas en el encabezado.
- Actualización de la sección 8.3 (licencia del modelo OCR).

### Estado

- Documento `docs/ANTEPROYECTO.md` aprobado.
- Versión aprobada: 1.3.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [THIRD_PARTY_NOTICES v1.0.0] — 2026-11-10

### Aprobado

- Creación del archivo `THIRD_PARTY_NOTICES.md` con el inventario inicial de dependencias.
- Documentación de licencias del backend, frontend, bases de datos y herramientas de desarrollo.
- Declaración de compatibilidad con la licencia propietaria.
- Establecimiento del procedimiento para incorporar nuevas dependencias.

### Estado

- Documento `THIRD_PARTY_NOTICES.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [LICENSE v1.0.0] — 2026-11-10

### Aprobado

- Creación del archivo `LICENSE` con la licencia propietaria.
- Titularidad exclusiva de BoxStone sobre el Software.
- Concesión de uso limitada, no exclusiva, no transferible y revocable.
- Restricciones de uso, copia, modificación, distribución e ingeniería inversa.
- Compatibilidad con dependencias permisivas (MIT, BSD, Apache 2.0, PSF).
- Prohibición de incorporar dependencias GPL/AGPL.
- Condiciones para contribuciones mediante cesión de derechos.
- Legislación aplicable: República del Perú.

### Estado

- Documento `LICENSE` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-002 v1.1.0] — 2026-11-10

### Aprobado

- Actualización del diseño general y diagramas de la versión 1.0.0 a la 1.1.0.
- Remisión de la sección 8 (ejecución multiplataforma) a ME-013.
- Remisión de la arquitectura conceptual a ME-007.
- Unificación del estado del documento a Aprobado.
- Ampliación de referencias cruzadas.

### Estado

- Documento `docs/DIAGRAMAS.md` aprobado.
- Versión aprobada: 1.1.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-005 v0.2.0] — 2026-11-10

### Aprobado

- Actualización del diseño funcional de la versión 0.1.0 a la 0.2.0.
- Remisión de la estructura de intercambio de datos a ME-009.
- Remisión de estados de procesamiento a ME-009 y ME-010.
- Remisión de la gestión de errores a ME-010.
- Ampliación de referencias cruzadas.
- Actualización de decisiones pendientes.
- Unificación del estado del documento a Aprobado.

### Estado

- Documento `docs/DISENO_FUNCIONAL.md` aprobado.
- Versión aprobada: 0.2.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-004 v0.2.0] — 2026-11-10

### Aprobado

- Actualización de casos de uso de la versión 0.1.0 a la 0.2.0.
- Corrección del typo "Vali Bdar" → "Validar".
- Incorporación de la columna "Etapa" en actores y casos de uso.
- Nota sobre Docente y Administrador como funcionalidad de Etapa 2+.
- Actualización de decisiones pendientes.
- Ampliación de referencias cruzadas.
- Unificación del estado del documento a Aprobado.

### Estado

- Documento `docs/CASOS_DE_USO.md` aprobado.
- Versión aprobada: 0.2.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-003 v0.2.0] — 2026-11-10

### Aprobado

- Actualización de requisitos de la versión 0.1.0 a la 0.2.0.
- Remisión de RNF-029 a ME-013.
- Actualización de la sección 11 con estado de cada aspecto pendiente.
- Ampliación de la trazabilidad documental.
- Actualización de referencias cruzadas.
- Unificación del estado del documento a Aprobado.

### Estado

- Documento `docs/REQUERIMIENTOS.md` aprobado.
- Versión aprobada: 0.2.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-001 v1.2.0] — 2026-11-10

### Aprobado

- Actualización del anteproyecto de la versión 1.1.0 a la 1.2.0.
- Reemplazo de la sección 5 (módulos) por referencia a ME-006.
- Remisión de requisitos a ME-003.
- Remisión de arquitectura a ME-007 y ME-008.
- Remisión de distribución y funcionamiento sin conexión a ME-013.
- Remisión de seguridad y pruebas a ME-010 y ME-011.
- Actualización de la sección 16 con la lista real de documentos.
- Unificación del estado del documento a Aprobado.
- Actualización de referencias cruzadas.

### Estado

- Documento `docs/ANTEPROYECTO.md` aprobado.
- Versión aprobada: 1.2.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-012 v1.0.0] — 2026-11-10

### Aprobado

- Aprobación formal de las convenciones de código y estilo.
- Definición de convenciones de nomenclatura en Python y TypeScript.
- Definición de organización de archivos y módulos.
- Definición de reglas de tipado estático.
- Definición de manejo de errores y documentación interna.
- Adopción de `ruff` + `mypy` en backend y `ESLint` + `Prettier` + `tsc --noEmit` en frontend.
- Adopción de Conventional Commits y formato de ramas.
- Definición de reglas de revisión antes de integrar código.

### Estado

- Documento `docs/CONVENCIONES_CODIGO.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-011 v1.0.0] — 2026-11-10

### Aprobado

- Aprobación formal de la política de pruebas y validación matemática.
- Definición de niveles de prueba.
- Definición de tipos de prueba matemática.
- Definición de criterios mínimos por módulo.
- Catálogo inicial de casos de referencia para la Etapa 1.
- Definición de la integración con ME-010 y ME-009.
- Adopción de `pytest` + `pytest-cov` en backend y `Vitest` en frontend.
- Definición de módulo terminado.

### Estado

- Documento `docs/POLITICA_PRUEBAS.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-013 v1.0.0] — 2026-11-10

### Aprobado

- Aprobación formal de la estrategia de ejecución en PC y dispositivos móviles.
- Adopción de la modalidad principal: backend local en PC y frontend PWA.
- Definición del alcance del funcionamiento sin conexión.
- Definición de la estrategia de distribución e instalación.
- Definición del mecanismo de comunicación entre frontend y backend.
- Definición de requisitos mínimos de hardware.
- Incorporación del objetivo futuro de ejecución autónoma en dispositivos móviles.
- Ajuste del alcance del funcionamiento sin conexión.

### Estado

- Documento `docs/ESTRATEGIA_EJECUCION.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-010 v1.0.0] — 2026-11-10

### Aprobado

- Aprobación formal de la norma de validación matemática y seguridad de entrada.
- Definición del modelo de validación en capas.
- Definición de reglas de parseo controlado y listas blancas.
- Definición del control de recursos.
- Definición de la clasificación uniforme de errores.
- Definición de las reglas de verificación y trazabilidad.

### Estado

- Documento `docs/VALIDACION_MATEMATICA.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-009 v1.0.0] — 2026-11-10

### Aprobado

- Aprobación formal del contrato de API.
- Definición de la estructura uniforme de respuesta.
- Definición de códigos de estado HTTP.
- Catálogo de endpoints de la Etapa 1.
- Definición de reglas de versionado.
- Definición de la integración con el historial.
- Definición de reglas de seguridad y CORS.
- Incorporación de la cláusula de licencia propietaria.

### Estado

- Documento `docs/CONTRATO_API.md` aprobado.
- Versión aprobada: 1.0.0.
- Fecha de aprobación: 10 de noviembre de 2026.

## [ME-008 v1.0.0] — 2026-11-10

### Aprobado

- Aprobación formal de la estructura oficial del proyecto.
- Definición de la estructura de la raíz, del backend y del frontend.
- Correspondencia entre módulos y carpetas de `engines`.
- Definición de convenciones de nombres y archivos excluidos.
- Resolución del duplicado del anteproyecto.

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
