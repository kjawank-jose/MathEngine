# BOXSTONE
# MathEngine — ESTRUCTURA DEL PROYECTO

**Código:** ME-008
**Versión:** 1.0.0
**Fecha:** 10 de noviembre de 2026
**Estado:** Aprobado
**Documento relacionado:** ME-001 — Anteproyecto de software
**Documento relacionado:** ME-002 — Diseño general y diagramas
**Documento relacionado:** ME-003 — Especificación de requisitos
**Documento relacionado:** ME-004 — Casos de uso y diagramas de interacción
**Documento relacionado:** ME-005 — Diseño funcional y especificación detallada de módulos
**Documento relacionado:** ME-006 — Catálogo de módulos matemáticos y científicos
**Documento relacionado:** ME-007 — Arquitectura técnica detallada

**Titular del proyecto:** BoxStone
**Identificador técnico:** kjwank

© 2026 BoxStone. Todos los derechos reservados.

---

# 1. PROPÓSITO

Definir la estructura oficial de carpetas y archivos de MathEngine, estableciendo la organización del backend, el frontend, la documentación y los archivos de control del proyecto.

Este documento constituye la referencia obligatoria para la creación de archivos y carpetas durante la implementación.

Su contenido deberá respetarse salvo que se registre formalmente una modificación conforme al procedimiento de control de cambios establecido en ME-007 y en `CHANGELOG.md`.

# 2. ALCANCE

Este documento comprende:

- La estructura de la raíz del proyecto.
- La organización interna del backend.
- La organización interna del frontend.
- La ubicación de pruebas, configuración y documentación.
- La correspondencia entre módulos matemáticos y carpetas del motor.
- Las convenciones de nombres de archivos y carpetas.

No comprende:

- El detalle del código de cada módulo.
- El contrato de la API (documento ME-009).
- Las convenciones de estilo de código (documento ME-012).
- La estrategia de ejecución PC/móvil (documento ME-013).

# 3. PRINCIPIOS DE ORGANIZACIÓN

La estructura deberá cumplir los siguientes principios:

1. Separación clara entre backend, frontend y documentación.
2. Correspondencia entre los módulos matemáticos de ME-006 y las carpetas del motor.
3. Simetría entre el código y sus pruebas.
4. Aislamiento de la lógica transversal (configuración, errores, validación) respecto de la lógica matemática.
5. Nombres predecibles y consistentes.
6. Ausencia de archivos generados o temporales dentro del control de versiones.
7. Posibilidad de incorporar nuevos módulos sin reorganizar los existentes.

# 4. ESTRUCTURA DE LA RAÍZ

```text
D:\MathEngine
│
├── backend
├── frontend
│
├── docs
│   ├── ANTEPROYECTO.md
│   ├── ARQUITECTURA.md
│   ├── DIAGRAMAS.md
│   ├── ESTRUCTURA.md
│   ├── REQUERIMIENTOS.md
│   ├── DECISIONES_TECNICAS.md
│   ├── ESTADO_PROYECTO.md
│   ├── MODULOS_MATEMATICOS.md
│   ├── INSTALACION.md
│   ├── MANUAL_USUARIO.md
│   └── MANUAL_TECNICO.md
│
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
└── README.md

5. ESTRUCTURA DEL BACKEND
El backend se organiza en capas transversales y en un directorio de motores subdividido por módulo matemático.

5.1. Visión objetivo

backend
│
├── app
│   ├── main.py
│   │
│   ├── core
│   │   ├── config.py
│   │   ├── errors.py
│   │   └── security.py
│   │
│   ├── api
│   │   └── v1
│   │       ├── router.py
│   │       └── routes_math.py
│   │
│   ├── schemas
│   │   ├── common.py
│   │   └── math.py
│   │
│   ├── services
│   │   └── math_service.py
│   │
│   └── engines
│       ├── common
│       │   ├── safe_parser.py
│       │   └── limits.py
│       ├── algebra
│       ├── calculus
│       │   ├── differential.py
│       │   └── integral.py
│       ├── multivariable
│       ├── differential_equations
│       ├── linear_algebra
│       ├── series
│       ├── transforms
│       ├── numerical_methods
│       ├── complex_analysis
│       ├── probability
│       ├── optimization
│       ├── discrete_math
│       ├── physics_mechanics
│       ├── physics_electromagnetism
│       ├── physics_waves
│       ├── fluid_mechanics
│       ├── electrical_engineering
│       ├── control_systems
│       ├── biomedical
│       ├── image_processing
│       ├── modeling
│       ├── geometry
│       └── abstract_algebra
│
├── tests
│   ├── engines
│   └── api
│
├── requirements.txt
├── .env.example
└── README.md

5.2. Alcance por etapa
Etapa	Carpetas de engines a crear
Etapa 1 — Fundamentos	common, algebra, calculus, linear_algebra
Etapa 2 — Ingeniería matemática	multivariable, differential_equations, series, transforms, numerical_methods, probability
Etapa 3 — Especialización	optimization, fluid_mechanics, control_systems, biomedical, image_processing, modeling, geometry, physics_mechanics, physics_electromagnetism, electrical_engineering
Etapa 4 — Ampliación científica	complex_analysis, discrete_math, physics_waves, abstract_algebra
El resto del árbol descrito en 5.1 se considera visión objetivo. Las carpetas no incluidas en una etapa no deberán crearse hasta que su etapa correspondiente inicie.

5.3. Correspondencia con ME-006
Módulo ME-006	Carpeta en engines
ME-M01 Álgebra	algebra
ME-M02 Cálculo diferencial	calculus
ME-M03 Cálculo integral	calculus
ME-M04 Cálculo multivariable	multivariable
ME-M05 Ecuaciones diferenciales	differential_equations
ME-M06 Álgebra lineal	linear_algebra
ME-M07 Sucesiones y series	series
ME-M08 Transformadas	transforms
ME-M09 Métodos numéricos	numerical_methods
ME-M10 Números complejos	complex_analysis
ME-M11 Probabilidad y estadística	probability
ME-M12 Optimización	optimization
ME-M13 Matemática discreta	discrete_math
ME-M14 Física: mecánica	physics_mechanics
ME-M15 Física: electricidad y magnetismo	physics_electromagnetism
ME-M16 Física: ondas, óptica y termodinámica	physics_waves
ME-M17 Fluidos y transferencia de calor	fluid_mechanics
ME-M18 Ingeniería eléctrica y electrónica	electrical_engineering
ME-M19 Vibraciones y control	control_systems
ME-M20 Matemática aplicada a biomédica	biomedical
ME-M21 Análisis de imágenes	image_processing
ME-M22 Modelado y simulación	modeling
ME-M23 Geometría analítica	geometry
ME-M24 Álgebra abstracta	abstract_algebra

6. ESTRUCTURA DEL FRONTEND

frontend
│
├── src
│   ├── main.tsx
│   ├── App.tsx
│   │
│   ├── api
│   │   └── client.ts
│   │
│   ├── types
│   │   └── api.ts
│   │
│   ├── components
│   │   ├── MathInput.tsx
│   │   ├── MathRender.tsx
│   │   └── ResultPanel.tsx
│   │
│   ├── pages
│   │   └── Home.tsx
│   │
│   └── styles
│       └── global.css
│
├── public
├── index.html
├── package.json
├── tsconfig.json
├── vite.config.ts
└── README.md

Las carpetas adicionales (hooks, context, utils) se incorporarán cuando su necesidad esté justificada por un requisito concreto.

7. PRUEBAS
Las pruebas del backend se ubican en backend/tests y replican la estructura de backend/app.

backend/tests
├── engines
│   ├── common
│   ├── algebra
│   ├── calculus
│   └── linear_algebra
└── api

Cada módulo matemático implementado deberá incorporar al menos:

Una prueba de resultado correcto con caso de referencia.

Una prueba de entrada inválida.

Una prueba de caso límite documentado.

Los criterios detallados se establecerán en ME-011.

8. ARCHIVOS DE CONTROL
Archivo	Ubicación	Función
README.md	raíz	Descripción general y guía de inicio
CHANGELOG.md	raíz	Registro histórico de cambios
CONTRIBUTING.md	raíz	Reglas de contribución
LICENSE	raíz	Licencia del proyecto (pendiente de definición)
.gitignore	raíz	Exclusión de archivos no versionados
9. CONVENCIONES DE NOMBRES
Carpetas y archivos en minúsculas.

Separación de palabras con guion bajo en Python (differential_equations).

Separación de palabras con guion bajo en archivos TypeScript de lógica (api_client.ts).

Componentes React en PascalCase (MathInput.tsx).

Nombres de pruebas precedidos por test_ en Python.

Sin espacios ni caracteres especiales en nombres de archivos.

Sin acentos en nombres de archivos, carpetas o rutas.

Documentos de docs/ en MAYÚSCULAS con guion bajo (CONTRATO_API.md).

10. ARCHIVOS EXCLUIDOS DEL CONTROL DE VERSIONES
El archivo .gitignore deberá excluir, como mínimo:

backend/.venv/ o backend/venv/

backend/__pycache__/

backend/*.pyc

backend/*.db

backend/.env

frontend/node_modules/

frontend/dist/

frontend/.vite/

Archivos temporales del sistema operativo.

La lista definitiva deberá quedar registrada en el propio .gitignore.

11. REGLAS DE ORGANIZACIÓN
Ningún archivo generado automáticamente deberá versionarse.

La lógica matemática no deberá importar código de la capa de presentación.

La capa de presentación no deberá contener lógica matemática.

Los módulos de engines no deberán depender entre sí salvo a través de common.

Toda nueva carpeta deberá estar justificada por un requisito o por un módulo de ME-006.

Los documentos de docs/ no deberán duplicarse con sufijos de versión; el control se realiza en el encabezado y en CHANGELOG.md.

12. DECISIONES PENDIENTES

1. Licencia del código propio.
2. Incorporación de carpetas adicionales en frontend cuando exista requisito.
3. Estructura definitiva del contrato de API (ME-009).

# 12.1. NOTA DE CONTROL

El archivo `ANTEPROYECTO_v1.0.0.md` fue retirado. Se conserva un único
`ANTEPROYECTO.md` como fuente vigente. El control de versiones se realiza
mediante el encabezado del documento y `CHANGELOG.md`, conforme a la
regla 6 de la sección 11.

13. CONTROL DE VERSIONES
Versión	Fecha	Descripción
0.1.0	10/11/2026	Creación de la estructura oficial del proyecto.

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 0.1.0 | 10/11/2026 | Creación de la estructura oficial del proyecto. |
| 1.0.0 | 10/11/2026 | Aprobación formal de la estructura del proyecto. |

14. ESTADO DEL DOCUMENTO
Estado actual: Aprobado.

Este documento ha sido revisado y aprobado por BoxStone y constituye
la referencia oficial de estructura del proyecto MathEngine.

Las modificaciones posteriores deberán registrarse en el control de versiones y en CHANGELOG.md.

BOXSTONE
Titular y responsable del proyecto MathEngine.

© 2026 BoxStone. Todos los derechos reservados.