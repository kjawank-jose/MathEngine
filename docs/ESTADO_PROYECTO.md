# BOXSTONE
# ESTADO GENERAL DEL PROYECTO

**Proyecto:** MathEngine
**Código:** ME-PROYECTO
**Titular:** BoxStone
**Identificador técnico:** kjwank
**Versión del documento:** 1.4.0
**Fecha de actualización:** 10 de noviembre de 2026

© 2026 BoxStone. Todos los derechos reservados.

---

## 1. Estado general

MathEngine se encuentra en la etapa de planificación y diseño técnico, con la **fase documental cerrada**.

Toda la documentación de análisis, diseño y referencia técnica ha sido revisada, corregida y aprobada formalmente. La licencia del proyecto ha sido formalizada como **licencia propietaria (todos los derechos reservados)**, con su correspondiente archivo `LICENSE` y el registro de avisos de terceros en `THIRD_PARTY_NOTICES.md`.

Los manuales de instalación, técnico y de usuario cuentan con su encabezado formal y quedan pendientes de contenido, el cual se completará una vez que exista una versión funcional del código.

La programación aún no ha comenzado. No se iniciará hasta que se declaren la línea base documental mediante Git y se prepare el entorno de desarrollo.

## 2. Documentación del proyecto

### 2.1. Documentos de gestión y control (raíz)

| Documento | Versión | Estado |
|-----------|---------|--------|
| `README.md` | 1.0.0 | Aprobado |
| `CHANGELOG.md` | — | Vigente |
| `CONTRIBUTING.md` | 1.0.0 | Aprobado |
| `LICENSE` | 1.0.0 | Aprobado — Licencia propietaria |
| `THIRD_PARTY_NOTICES.md` | 1.0.0 | Aprobado |
| `docs/ESTADO_PROYECTO.md` | 1.4.0 | Vigente |
| `docs/DECISIONES_TECNICAS.md` | 0.1.0 | Aprobado |

### 2.2. Documentos de análisis y diseño

| Código | Documento | Versión | Estado |
|--------|-----------|---------|--------|
| ME-001 | ANTEPROYECTO.md | 1.3.0 | Aprobado |
| ME-002 | DIAGRAMAS.md | 1.1.0 | Aprobado |
| ME-003 | REQUERIMIENTOS.md | 0.2.0 | Aprobado |
| ME-004 | CASOS_DE_USO.md | 0.2.0 | Aprobado |
| ME-005 | DISENO_FUNCIONAL.md | 0.2.0 | Aprobado |
| ME-006 | MODULOS_MATEMATICOS.md | 0.2.0 | Aprobado |
| ME-007 | ARQUITECTURA.md | 0.2.0 | Aprobado |
| ME-008 | ESTRUCTURA.md | 1.0.0 | Aprobado |

### 2.3. Documentos técnicos de referencia

| Código | Documento | Versión | Estado |
|--------|-----------|---------|--------|
| ME-009 | CONTRATO_API.md | 1.0.0 | Aprobado |
| ME-010 | VALIDACION_MATEMATICA.md | 1.1.0 | Aprobado |
| ME-011 | POLITICA_PRUEBAS.md | 1.0.0 | Aprobado |
| ME-012 | CONVENCIONES_CODIGO.md | 1.1.0 | Aprobado |
| ME-013 | ESTRATEGIA_EJECUCION.md | 1.1.0 | Aprobado |

### 2.4. Manuales

| Código | Documento | Versión | Estado |
|--------|-----------|---------|--------|
| ME-014 | INSTALACION.md | 0.1.0 | Encabezado creado — pendiente de contenido |
| ME-015 | MANUAL_TECNICO.md | 0.1.0 | Encabezado creado — pendiente de contenido |
| ME-016 | MANUAL_USUARIO.md | 0.1.0 | Encabezado creado — pendiente de contenido |

**Nota:** los manuales ME-014, ME-015 y ME-016 se completarán una vez que exista código funcional, conforme a lo establecido en ME-011 (definición de módulo terminado).

## 3. Lineamientos y decisiones establecidos

### 3.1. Identidad del proyecto

- Titular y propietario del proyecto: BoxStone.
- Identificador técnico: kjwank.
- Base de datos: `kjwank_mathengine`.
- API: `kjwank_mathengine_api`.
- Paquete Python: `kjwank_mathengine`.

### 3.2. Stack técnico

- Backend: Python y FastAPI.
- Frontend: React, TypeScript y Vite.
- Motor matemático: SymPy, NumPy, SciPy y mpmath.
- Representación matemática: KaTeX.
- Gráficos: Plotly.js y Matplotlib.
- Procesamiento de imágenes: OpenCV, pix2tex (con licencia del modelo a verificar).
- Persistencia inicial: SQLite. PostgreSQL como alternativa futura.

### 3.3. Principios de diseño

- Prioridad por herramientas gratuitas y de código abierto.
- Procesamiento local como principio de diseño.
- El sistema no requiere conexión a Internet. En la Etapa 1, los dispositivos móviles acceden al backend local mediante la red local (ME-013).
- Objetivo futuro: ejecución autónoma en PC y en dispositivos móviles (ME-013, sección 10.1).
- No incorporar servicios comerciales o APIs de pago sin evaluación y autorización previa.
- Mantener separación entre los módulos matemáticos, científicos y de presentación.
- No ejecutar código arbitrario introducido por los usuarios (ME-010).
- Validar las expresiones antes de iniciar los cálculos (ME-010).

### 3.4. Licencia y propiedad intelectual

- Licencia del código propio: **propietaria (todos los derechos reservados)**, conforme a `LICENSE` v1.0.0.
- Legislación aplicable: República del Perú.
- Titularidad exclusiva de BoxStone sobre el Software.
- Prohibición de incorporar dependencias con licencia GPL, AGPL u otra licencia copyleft.
- Todas las dependencias utilizadas tienen licencias permisivas (MIT, BSD, Apache 2.0, PSF o dominio público), documentadas en `THIRD_PARTY_NOTICES.md`.
- Toda contribución externa requiere la aceptación del Acuerdo de Cesión de Derechos (CLA), conforme a `CONTRIBUTING.md`.

### 3.5. Herramientas de calidad

- Backend: `ruff`, `mypy`, `pytest`, `pytest-cov`.
- Frontend: `ESLint`, `Prettier`, `tsc --noEmit`, `Vitest`.
- Convención de commits: Conventional Commits.
- Convención de versionado: `0.x.y` borrador, `1.0.0` aprobado, `1.x.y` aprobado con modificaciones.

## 4. Actividades completadas

- Creación de la carpeta principal `D:\MathEngine`.
- Inicialización del repositorio Git local.
- Creación de la estructura inicial de carpetas (`backend/`, `frontend/`, `docs/`).
- Elaboración y aprobación del anteproyecto ME-001 (v1.3.0).
- Elaboración y aprobación del diseño general ME-002 (v1.1.0).
- Elaboración y aprobación de los requisitos ME-003 (v0.2.0).
- Elaboración y aprobación de los casos de uso ME-004 (v0.2.0).
- Elaboración y aprobación del diseño funcional ME-005 (v0.2.0).
- Elaboración y aprobación del catálogo de módulos ME-006 (v0.2.0).
- Elaboración y aprobación de la arquitectura técnica ME-007 (v0.2.0).
- Elaboración y aprobación de la estructura del proyecto ME-008 (v1.0.0).
- Elaboración y aprobación del contrato de API ME-009 (v1.0.0).
- Elaboración y aprobación de la norma de validación matemática ME-010 (v1.1.0).
- Elaboración y aprobación de la política de pruebas ME-011 (v1.0.0).
- Elaboración y aprobación de las convenciones de código ME-012 (v1.1.0).
- Elaboración y aprobación de la estrategia de ejecución ME-013 (v1.1.0).
- Creación de los encabezados formales de los manuales ME-014, ME-015 y ME-016.
- **Formalización de la licencia propietaria** en `LICENSE` v1.0.0.
- **Creación del inventario de avisos de terceros** en `THIRD_PARTY_NOTICES.md` v1.0.0.
- **Creación del `README.md`** v1.0.0.
- **Creación del `CONTRIBUTING.md`** v1.0.0, con el Acuerdo de Cesión de Derechos (CLA).
- Auditoría documental completa de ME-001 a ME-005: corrección de inconsistencias, remisión de contenidos duplicados a sus documentos de referencia, unificación de estados y actualización de referencias cruzadas.
- Auditoría de consistencia de los documentos de licencia: alineación de ME-001, ME-007, ME-010, ME-012 y ME-013 con la licencia propietaria.
- Consolidación del `CHANGELOG.md` con las entradas ME-001 a ME-013, `LICENSE`, `THIRD_PARTY_NOTICES.md`, `README.md` y `CONTRIBUTING.md`.
- Incorporación de la identidad BoxStone y las convenciones técnicas kjwank.

## 5. Actividades pendientes

1. Verificar que la licencia del modelo OCR (`pix2tex` o alternativa) sea compatible con la licencia propietaria, antes de su incorporación al producto.
2. Establecer la línea base documental mediante Git (commit y etiqueta `docs-v1.0`).
3. Preparar el entorno de desarrollo:
   - Instalación de Python y creación del entorno virtual.
   - Instalación de Node.js y de las dependencias del frontend.
   - Configuración de las herramientas de calidad (`ruff`, `mypy`, `ESLint`, `Prettier`).
4. Completar el contenido de los manuales ME-014, ME-015 y ME-016 cuando exista código funcional.
5. Iniciar la implementación del primer módulo de la Etapa 1 conforme a ME-008, ME-009, ME-010 y ME-011.

## 6. Política de control del proyecto

- Toda modificación importante deberá registrarse en `CHANGELOG.md`.
- Las decisiones técnicas deberán documentarse antes de implementarse.
- Los documentos aprobados no deberán modificarse sin registrar la correspondiente actualización de versión.
- No se incorporarán dependencias, servicios o herramientas que impliquen costos sin evaluación y autorización previa.
- No se incorporarán dependencias con licencia GPL, AGPL u otra licencia copyleft, salvo autorización expresa y documentada.
- Toda contribución externa requiere la aceptación del Acuerdo de Cesión de Derechos (CLA).
- La documentación constituye la referencia oficial para continuar el desarrollo de MathEngine.

## 7. Próxima actividad

Las siguientes actividades programadas son:

1. Verificar la licencia del modelo OCR a utilizar.
2. Establecer la línea base documental mediante Git.
3. Preparar el entorno de desarrollo.
4. Iniciar la implementación del primer módulo de la Etapa 1.

Una vez completadas estas actividades, la fase de implementación quedará formalmente iniciada.

---

**Documento de control interno — BoxStone**

**MathEngine — Plataforma de resolución matemática y científica para ingeniería**

© 2026 BoxStone. Todos los derechos reservados.