# BOXSTONE
# MathEngine — Plataforma de resolución matemática y científica para ingeniería

**Titular del proyecto:** BoxStone
**Identificador técnico:** kjwank
**Versión del documento:** 1.0.0
**Fecha:** 10 de noviembre de 2026
**Estado del proyecto:** En fase de diseño técnico (sin código implementado aún)

© 2026 BoxStone. Todos los derechos reservados.

---

## 1. Descripción general

MathEngine es una plataforma de cálculo matemático, análisis científico y resolución de problemas de ingeniería. Su finalidad es proporcionar herramientas para resolver ejercicios de matemáticas avanzadas, física y disciplinas relacionadas con las ciencias aplicadas, con énfasis en la explicación paso a paso y en las aplicaciones de ingeniería.

El proyecto está diseñado para funcionar en computadoras y dispositivos móviles, priorizando tecnologías gratuitas, de código abierto y procesamiento local.

**Enfoque educativo:** MathEngine no se limita a entregar respuestas; procura explicar cómo se obtienen.

---

## 2. Estado actual del proyecto

⚠️ **El proyecto se encuentra en fase de planificación y diseño técnico.** Aún no hay código implementado.

La documentación de diseño está completa y aprobada. La siguiente etapa es la preparación del entorno de desarrollo y el inicio de la implementación del primer módulo de la Etapa 1.

| Fase | Estado |
|------|--------|
| Documentación de análisis y diseño (ME-001 a ME-013) | ✅ Completada y aprobada |
| Licencia y avisos de terceros | ✅ Aprobados |
| Manuales (ME-014, ME-015, ME-016) | 🟡 Encabezados creados — pendientes de contenido |
| Preparación del entorno | ⏳ Pendiente |
| Implementación del código | ⏳ Pendiente |

---

## 3. Stack técnico

| Capa | Tecnología |
|------|------------|
| Backend | Python + FastAPI |
| Frontend | React + TypeScript + Vite |
| Motor matemático | SymPy, NumPy, SciPy, mpmath |
| Unidades físicas | Pint |
| Representación matemática | KaTeX |
| Gráficos | Plotly.js, Matplotlib |
| Procesamiento de imágenes | OpenCV, pix2tex (a evaluar) |
| Base de datos | SQLite (Etapa 1), PostgreSQL (futuro) |
| Control de versiones | Git |

Todas las tecnologías son gratuitas y de código abierto, con licencias permisivas (MIT, BSD, Apache 2.0, PSF o dominio público) compatibles con la licencia propietaria del producto.

---

## 4. Estructura del proyecto

```text
MathEngine/
├── backend/                  # Código del backend (Python + FastAPI)
├── frontend/                 # Código del frontend (React + TypeScript + Vite)
├── docs/                     # Documentación del proyecto
│   ├── ANTEPROYECTO.md            (ME-001)
│   ├── DIAGRAMAS.md               (ME-002)
│   ├── REQUERIMIENTOS.md          (ME-003)
│   ├── CASOS_DE_USO.md            (ME-004)
│   ├── DISENO_FUNCIONAL.md        (ME-005)
│   ├── MODULOS_MATEMATICOS.md     (ME-006)
│   ├── ARQUITECTURA.md            (ME-007)
│   ├── ESTRUCTURA.md              (ME-008)
│   ├── CONTRATO_API.md            (ME-009)
│   ├── VALIDACION_MATEMATICA.md   (ME-010)
│   ├── POLITICA_PRUEBAS.md        (ME-011)
│   ├── CONVENCIONES_CODIGO.md     (ME-012)
│   ├── ESTRATEGIA_EJECUCION.md    (ME-013)
│   ├── INSTALACION.md             (ME-014)
│   ├── MANUAL_TECNICO.md          (ME-015)
│   ├── MANUAL_USUARIO.md          (ME-016)
│   ├── ESTADO_PROYECTO.md
│   └── DECISIONES_TECNICAS.md
├── .gitignore
├── CHANGELOG.md              # Registro cronológico de cambios
├── CONTRIBUTING.md           # Reglas de contribución
├── LICENSE                   # Licencia propietaria
├── README.md                 # Este archivo
└── THIRD_PARTY_NOTICES.md    # Avisos de licencias de terceros
```

La estructura detallada del backend y del frontend se define en `docs/ESTRUCTURA.md` (ME-008).

---

## 5. Documentación

La documentación oficial del proyecto está en la carpeta `docs/`. Los documentos principales son:

### 5.1. Documentos de análisis y diseño

| Código | Documento | Descripción |
|--------|-----------|-------------|
| ME-001 | Anteproyecto | Visión general, objetivos, alcance y justificación |
| ME-002 | Diseño general y diagramas | Arquitectura conceptual y flujos |
| ME-003 | Requisitos | Requisitos funcionales y no funcionales |
| ME-004 | Casos de uso | Interacciones entre usuarios y sistema |
| ME-005 | Diseño funcional | Especificación de módulos |
| ME-006 | Módulos matemáticos | Catálogo de 24 módulos y 6 transversales |
| ME-007 | Arquitectura | Arquitectura técnica detallada |
| ME-008 | Estructura | Estructura de carpetas y archivos |

### 5.2. Documentos técnicos de referencia

| Código | Documento | Descripción |
|--------|-----------|-------------|
| ME-009 | Contrato de API | Endpoints, formatos y códigos de error |
| ME-010 | Validación matemática | Reglas de validación y seguridad |
| ME-011 | Política de pruebas | Niveles y criterios de prueba |
| ME-012 | Convenciones de código | Estilo, tipado, licencias en código |
| ME-013 | Estrategia de ejecución | Modalidad de ejecución PC/móvil |

### 5.3. Documentos de gestión

- `docs/ESTADO_PROYECTO.md` — Estado general del proyecto.
- `docs/DECISIONES_TECNICAS.md` — Registro de decisiones técnicas.
- `CHANGELOG.md` — Registro cronológico de cambios.
- `THIRD_PARTY_NOTICES.md` — Avisos de licencias de terceros.

### 5.4. Manuales (pendientes de contenido)

- `docs/INSTALACION.md` (ME-014)
- `docs/MANUAL_TECNICO.md` (ME-015)
- `docs/MANUAL_USUARIO.md` (ME-016)

---

## 6. Requisitos para el desarrollo

Los requisitos mínimos orientativos se definen en `docs/ESTRATEGIA_EJECUCION.md` (ME-013), sección 9.

### 6.1. Computadora

| Componente | Mínimo | Recomendado |
|------------|--------|-------------|
| Procesador | 2 núcleos | 4 núcleos |
| Memoria RAM | 4 GB | 8 GB |
| Espacio en disco | 1 GB libre | 2 GB libres |
| Sistema operativo | Windows 10, Linux o macOS actualizado | Última versión estable |
| Python | 3.10 o superior | 3.11 o superior |
| Navegador | Chrome, Edge o Firefox actualizado | Última versión estable |

### 6.2. Dispositivo móvil (Etapa 1)

| Componente | Mínimo | Recomendado |
|------------|--------|-------------|
| Sistema operativo | Android 9 o iOS 14 | Versión actual |
| Navegador | Versión actual | Última versión estable |
| Memoria RAM | 3 GB | 4 GB o superior |
| Conexión | Red local al backend | Red local estable |

> En la Etapa 1, el móvil accede al backend local de la PC por red local. No ejecuta el motor matemático. La ejecución autónoma en móvil es un objetivo futuro (ver ME-013, sección 10.1).

---

## 7. Cómo empezar (cuando exista código)

⚠️ **Esta sección se completará cuando exista la primera versión funcional del código.**

Los pasos previstos serán:

1. Clonar el repositorio.
2. Instalar Python y crear el entorno virtual del backend.
3. Instalar las dependencias del backend (`pip install -r requirements.txt`).
4. Instalar Node.js e instalar las dependencias del frontend (`npm install`).
5. Configurar el archivo `.env` del backend.
6. Ejecutar el backend (`uvicorn` o `fastapi dev`).
7. Ejecutar el frontend (`npm run dev`).
8. Abrir la aplicación en el navegador.

El procedimiento detallado se documentará en `docs/INSTALACION.md` (ME-014).

---

## 8. Cómo contribuir

Las reglas para contribuir se definen en `CONTRIBUTING.md`.

**Nota importante:** MathEngine es un proyecto de **licencia propietaria**. Cualquier contribución requiere la aceptación previa de un acuerdo de cesión de derechos a favor de BoxStone, conforme a lo establecido en `LICENSE` sección 10 y en `CONTRIBUTING.md`.

---

## 9. Licencia

MathEngine se distribuye bajo una **licencia de software propietario** (todos los derechos reservados).

© 2026 BoxStone. Todos los derechos reservados.

La licencia completa se encuentra en el archivo `LICENSE` en la raíz del repositorio.

**Resumen:**

- El software es propiedad exclusiva de BoxStone.
- Se concede un derecho de uso limitado, no exclusivo, no transferible y revocable, conforme al contrato de adquisición o suscripción correspondiente.
- Queda prohibida la copia, modificación, distribución, sublicenciamiento e ingeniería inversa sin autorización expresa del Titular.
- Las dependencias de terceros conservan sus licencias originales (ver `THIRD_PARTY_NOTICES.md`).

Para consultas sobre licencias, permisos de uso o distribución, dirigirse al Titular del proyecto.

---

## 10. Advertencias

1. MathEngine es una herramienta de apoyo al estudio y al trabajo profesional. No sustituye el análisis, la verificación ni el criterio del usuario.
2. Los resultados deben interpretarse junto con el procedimiento, las condiciones y las advertencias presentadas por la aplicación.
3. Cuando un resultado sea aproximado, la aplicación lo indicará expresamente.
4. Cuando un resultado no pueda verificarse, la aplicación lo advertirá.
5. En el módulo de matemática aplicada a ingeniería biomédica (ME-M20), la herramienta no realiza interpretación clínica ni sustituye la evaluación de un profesional de la salud.

---

## 11. Contacto

**Titular:** BoxStone
**Proyecto:** MathEngine
**Identificador técnico:** kjwank

---

**BOXSTONE**
**MathEngine — Plataforma de resolución matemática y científica para ingeniería**

© 2026 BoxStone. Todos los derechos reservados.