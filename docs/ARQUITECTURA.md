# BOXSTONE
# MathEngine — ARQUITECTURA TÉCNICA DETALLADA

**Código:** ME-007
**Versión:** 0.2.0
**Fecha:** 10 de noviembre de 2026
**Estado:** Aprobado
**Fecha de aprobación:** 10 de noviembre de 2026
**Documento relacionado:** ME-001 — Anteproyecto de software
**Documento relacionado:** ME-002 — Diseño general y diagramas
**Documento relacionado:** ME-003 — Especificación de requisitos
**Documento relacionado:** ME-004 — Casos de uso y diagramas de interacción
**Documento relacionado:** ME-005 — Diseño funcional y especificación detallada de módulos
**Documento relacionado:** ME-006 — Catálogo de módulos matemáticos y científicos
**Documento relacionado:** ME-008 — Estructura del proyecto
**Documento relacionado:** ME-009 — Contrato de API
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

Definir la arquitectura técnica propuesta para MathEngine, estableciendo la organización de sus componentes, tecnologías candidatas, mecanismos de comunicación, almacenamiento, ejecución y seguridad.

Este documento constituye la base para determinar cómo se implementará el sistema.

Su contenido deberá ser revisado antes de establecer definitivamente las tecnologías y comenzar la programación.

# 2. PRINCIPIOS ARQUITECTÓNICOS

La arquitectura deberá cumplir los siguientes principios:

1. Modularidad: cada componente tendrá responsabilidades delimitadas.
2. Separación de responsabilidades: interfaz, procesamiento matemático y almacenamiento estarán desacoplados.
3. Reutilización: los servicios comunes podrán ser utilizados por distintos módulos.
4. Escalabilidad: será posible incorporar nuevas funciones sin reconstruir todo el sistema.
5. Portabilidad: se buscará compatibilidad con PC y dispositivos móviles.
6. Procesamiento local: se priorizará ejecutar las operaciones en el equipo del usuario cuando sea técnicamente viable.
7. Independencia tecnológica: se evitará depender innecesariamente de servicios externos.
8. Seguridad: las entradas y operaciones deberán validarse y controlarse.
9. Eficiencia: se optimizará el consumo de memoria, almacenamiento y procesamiento.
10. Mantenibilidad: la organización del código deberá facilitar su comprensión y evolución.
11. Cumplimiento de licencias: toda dependencia incorporada deberá ser compatible con la licencia propietaria del producto.

# 3. ARQUITECTURA GENERAL PROPUESTA

Se propone una arquitectura modular organizada en cuatro capas principales.

## 3.1. Capa de presentación

Responsable de la interacción con el usuario.

Componentes:

- Interfaz principal.
- Editor de expresiones matemáticas.
- Visualizador de resultados.
- Representación de fórmulas.
- Gráficas interactivas.
- Biblioteca de problemas.
- Laboratorio de simulación.
- Historial y exportación.

## 3.2. Capa de servicios y coordinación

Responsable de recibir solicitudes, validar datos y coordinar las operaciones.

Componentes:

- API de comunicación.
- Servicio de validación.
- Coordinador de operaciones.
- Servicio de gestión de módulos.
- Servicio de explicación.
- Servicio de historial.
- Servicio de exportación.

## 3.3. Capa de procesamiento matemático y científico

Responsable de ejecutar los cálculos.

Componentes:

- Motor matemático central.
- Módulos matemáticos especializados.
- Motor de cálculo numérico.
- Motor de simulación.
- Motor OCR.
- Motor de visualización.

## 3.4. Capa de almacenamiento

Responsable de conservar la información necesaria.

Componentes:

- Base de datos local.
- Biblioteca estructurada de problemas.
- Historial.
- Configuraciones.
- Metadatos.

Se priorizará el almacenamiento de datos estructurados y la generación de gráficas bajo demanda.

# 4. DIAGRAMA DE ARQUITECTURA

```mermaid
flowchart TB
    U[Usuario]

    subgraph PRESENTACION["Capa de presentación"]
        UI[Interfaz web]
        ED[Editor matemático]
        VIS[Visualización]
        LAB[Laboratorio]
        BIB[Biblioteca]
    end

    subgraph SERVICIOS["Capa de servicios"]
        API[API]
        VAL[Validador]
        COOR[Coordinador]
        EXP[Servicio de explicación]
        HIST[Servicio de historial]
        EXT[Servicio de exportación]
    end

    subgraph PROCESAMIENTO["Capa matemática y científica"]
        MOTOR[Motor matemático central]
        ALG[Álgebra y cálculo]
        NUM[Métodos numéricos]
        SIM[Simulación]
        OCR[Reconocimiento OCR]
        GRAF[Motor gráfico]
    end

    subgraph DATOS["Capa de almacenamiento"]
        DB[(Base de datos)]
        PROB[Biblioteca de problemas]
        CONFIG[Configuraciones]
    end

    U --> UI
    UI --> ED
    UI --> VIS
    UI --> LAB
    UI --> BIB

    UI --> API
    API --> VAL
    VAL --> COOR

    COOR --> MOTOR
    COOR --> OCR
    MOTOR --> ALG
    MOTOR --> NUM
    MOTOR --> SIM

    MOTOR --> EXP
    MOTOR --> GRAF
    GRAF --> VIS

    COOR --> HIST
    HIST --> DB
    BIB --> PROB
    PROB --> DB
    CONFIG --> DB
    API --> EXT
```

# 5. TECNOLOGÍAS CANDIDATAS

Las siguientes tecnologías constituyen la propuesta adoptada. Su incorporación definitiva está condicionada al cumplimiento de las pruebas de compatibilidad, rendimiento y licencias.

| Componente | Tecnología candidata | Función |
|---|---|---|
| Backend | Python | Lógica y procesamiento. |
| API | FastAPI | Comunicación entre interfaz y servicios. |
| Interfaz | React | Construcción de la aplicación. |
| Lenguaje frontend | TypeScript | Tipado y mantenimiento. |
| Entorno frontend | Vite | Desarrollo y compilación. |
| Matemática simbólica | SymPy | Álgebra y cálculo simbólico. |
| Cálculo numérico | NumPy | Operaciones numéricas. |
| Ciencia e ingeniería | SciPy | Métodos científicos y numéricos. |
| Precisión numérica | mpmath | Cálculos de precisión arbitraria. |
| Unidades | Pint | Gestión y conversión de unidades. |
| Gráficas | Matplotlib | Generación de gráficos. |
| Gráficas interactivas | Plotly.js | Exploración visual. |
| Fórmulas | KaTeX | Representación matemática. |
| Procesamiento de imágenes | OpenCV | Preparación de imágenes. |
| OCR matemático | pix2tex u otra alternativa | Reconocimiento de expresiones. |
| Base de datos inicial | SQLite | Almacenamiento local. |
| Control de versiones | Git | Seguimiento de cambios. |

**Criterio económico:** se priorizarán tecnologías gratuitas y de código abierto. No se incorporarán servicios de pago, APIs comerciales ni infraestructura externa de pago sin evaluación y aprobación expresa de BoxStone.

**Criterio de licencias:** todas las tecnologías listadas poseen licencias permisivas (MIT, BSD, Apache 2.0, PSF o dominio público) compatibles con la licencia propietaria de MathEngine. El detalle se documenta en `THIRD_PARTY_NOTICES.md`.

# 6. COMUNICACIÓN ENTRE COMPONENTES

Se propone utilizar una API interna para comunicar la interfaz con los servicios matemáticos.

La comunicación deberá contemplar:

- Solicitudes estructuradas.
- Respuestas estandarizadas.
- Identificación de operaciones.
- Validación de datos.
- Manejo de errores.
- Control de tiempos de ejecución.

Ejemplo conceptual:

```text
Interfaz
   |
   | Solicitud matemática
   v
API
   |
   v
Validador
   |
   v
Coordinador
   |
   v
Motor matemático
   |
   v
Módulo especializado
   |
   v
Resultado
   |
   v
Interfaz
```

La estructura definitiva de los mensajes y sus contratos se establece en **ME-009 — Contrato de API**.

# 7. POLÍTICA ECONÓMICA Y DE LICENCIAS

## 7.1. Política económica

Se establece como criterio obligatorio:

- No incorporar servicios comerciales o APIs de pago sin evaluación y aprobación expresa de BoxStone.
- Priorizar bibliotecas gratuitas y de código abierto.
- Evitar dependencias que generen costos recurrentes innecesarios.
- Evaluar cualquier costo potencial antes de incorporar una tecnología o servicio.

## 7.2. Licencia del software

MathEngine se distribuye bajo una **licencia de software propietario** (todos los derechos reservados), establecida formalmente en el archivo `LICENSE` en la raíz del proyecto.

La licencia propietaria establece:

- La titularidad exclusiva de BoxStone sobre el Software.
- La concesión de uso limitada, no exclusiva, no transferible y revocable.
- Las restricciones de copia, modificación, distribución, sublicenciamiento e ingeniería inversa.
- Las condiciones para contribuciones externas (cesión de derechos).
- La legislación aplicable (República del Perú).

## 7.3. Dependencias de terceros

MathEngine incorpora únicamente dependencias con licencias permisivas (MIT, BSD, Apache 2.0, PSF, dominio público) compatibles con la licencia propietaria del producto.

Las licencias de las dependencias se documentan en el archivo `THIRD_PARTY_NOTICES.md` en la raíz del proyecto.

Queda expresamente prohibida la incorporación de dependencias con licencia GPL, AGPL u otra licencia copyleft que obligue a liberar el código fuente, salvo autorización expresa y documentada del Titular.

## 7.4. Procedimiento para nuevas dependencias

Antes de incorporar cualquier nueva dependencia al proyecto, se deberá:

1. Verificar su licencia en el repositorio oficial o en el registro del paquete.
2. Confirmar que es una licencia permisiva o que, siendo otra, sea expresamente autorizada por el Titular.
3. Registrar la dependencia en `THIRD_PARTY_NOTICES.md`.
4. Actualizar la versión de dicho documento y registrar el cambio en `CHANGELOG.md`.

# 8. ARQUITECTURA DE EJECUCIÓN EN PC Y MÓVILES

La estrategia de ejecución en PC y dispositivos móviles se establece en **ME-013 — Estrategia de ejecución en PC y dispositivos móviles**, que adopta la Alternativa A (backend local en PC y frontend PWA) para la Etapa 1, con un instalador de escritorio como objetivo futuro.

Este documento no redefine esa decisión. Cualquier consulta sobre modalidad de ejecución, funcionamiento sin conexión o distribución deberá remitirse a ME-013.

# 9. ALMACENAMIENTO Y PERSISTENCIA

Se propone comenzar con SQLite para la primera versión.

La información que podría almacenarse incluye:

- Historial de operaciones.
- Configuraciones.
- Biblioteca de problemas.
- Metadatos.
- Preferencias del usuario.

Los resultados gráficos se generarán bajo demanda, evitando conservar copias innecesarias.

La posible evolución a PostgreSQL se evaluará si las necesidades futuras de concurrencia, acceso remoto o administración de datos lo justifican.

No se establece todavía una arquitectura de almacenamiento híbrida.

# 10. SEGURIDAD Y CONTROL DE EJECUCIÓN

La arquitectura deberá incorporar:

1. Validación de todas las entradas.
2. Restricción de operaciones matemáticas admitidas.
3. Prohibición de ejecutar código arbitrario del usuario.
4. Límites de tiempo de procesamiento.
5. Control del consumo de memoria.
6. Manejo seguro de archivos e imágenes.
7. Validación de rutas y nombres de archivos.
8. Protección de las comunicaciones cuando corresponda.
9. Registro controlado de errores.
10. Separación entre datos de usuario y lógica del sistema.

La formalización detallada de estos controles se establece en **ME-010 — Norma de validación matemática y seguridad de entrada**.

# 11. ESTRATEGIA DE DESARROLLO

Se propone implementar MathEngine progresivamente.

**Etapa 1 — Fundamentos**
- Estructura del proyecto.
- Configuración del entorno.
- API básica.
- Interfaz principal.
- Validación matemática.

**Etapa 2 — Núcleo matemático**
- Álgebra.
- Cálculo diferencial.
- Cálculo integral.
- Álgebra lineal.
- Explicaciones matemáticas.

**Etapa 3 — Visualización**
- Gráficas.
- Representación de funciones.
- Parámetros interactivos.

**Etapa 4 — Aplicaciones de ingeniería**
- Biblioteca de problemas.
- Modelos matemáticos.
- Simulaciones.

**Etapa 5 — Funciones complementarias**
- OCR.
- Historial.
- Exportación.
- Optimización.

La secuencia definitiva dependerá de las prioridades aprobadas y de las pruebas técnicas.

# 12. CRITERIOS DE CALIDAD ARQUITECTÓNICA

La arquitectura deberá permitir:

- Incorporar nuevos módulos sin modificar innecesariamente los existentes.
- Probar cada componente de forma independiente.
- Sustituir tecnologías sin reconstruir todo el sistema.
- Mantener consistencia en las entradas y salidas.
- Controlar errores de forma uniforme.
- Ejecutar cálculos con resultados reproducibles.
- Mantener un consumo razonable de recursos.
- Facilitar el mantenimiento del proyecto.
- Cumplir con las obligaciones de licencias de terceros.

# 13. DECISIONES PENDIENTES

Antes de aprobar la arquitectura se deberán resolver:

1. Selección definitiva del motor OCR y verificación de la licencia del modelo a utilizar.
2. Definición de la distribución e instalación para la versión estable.
3. Evaluación del rendimiento en equipos de recursos limitados.
4. Estrategia de pruebas y validación matemática (resuelta parcialmente por ME-011).
5. Organización definitiva del despliegue.

**Resueltas:**

- Selección entre las alternativas de ejecución PC/móvil: **resuelta en ME-013**.
- Alcance real del funcionamiento sin conexión: **resuelto en ME-013**.
- Evaluación de las bibliotecas matemáticas candidatas: **resuelta en ME-006 y ME-007**.
- Definición de la estructura definitiva de la API: **resuelta en ME-009**.
- Selección de los mecanismos de persistencia: **resuelta en el presente documento y en ME-008**.
- Licencia del código propio: **resuelta mediante la licencia propietaria (`LICENSE`)**.

# 14. CONTROL DE VERSIONES

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 0.1.0 | 10/11/2026 | Primera propuesta de arquitectura técnica detallada. |
| 0.2.0 | 10/11/2026 | Formalización de la licencia propietaria en la sección 7; incorporación de las subsecciones 7.2, 7.3 y 7.4; remisión de la arquitectura de ejecución (sección 8) a ME-013; incorporación del criterio de cumplimiento de licencias en la sección 2 y en los criterios de calidad (sección 12); actualización de la sección 13 con decisiones resueltas; ampliación de referencias cruzadas en el encabezado. |

# 15. ESTADO DEL DOCUMENTO

**Estado actual:** Aprobado.

Este documento ha sido revisado y aprobado por BoxStone y constituye la referencia oficial de arquitectura técnica de MathEngine.

Las modificaciones posteriores deberán registrarse en el control de versiones y en `CHANGELOG.md`.

---

**BOXSTONE**
Titular y responsable del proyecto MathEngine.

© 2026 BoxStone. Todos los derechos reservados.