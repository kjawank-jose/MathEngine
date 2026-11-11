# BOXSTONE
# MathEngine — DISEÑO GENERAL Y DIAGRAMAS

**Código:** ME-002
**Versión:** 1.1.0
**Fecha:** 10 de noviembre de 2026
**Estado:** Aprobado
**Fecha de aprobación:** 10 de noviembre de 2026
**Documento relacionado:** ME-001 — Anteproyecto de software
**Documento relacionado:** ME-003 — Especificación de requisitos
**Documento relacionado:** ME-004 — Casos de uso y diagramas de interacción
**Documento relacionado:** ME-005 — Diseño funcional y especificación detallada de módulos
**Documento relacionado:** ME-006 — Catálogo de módulos matemáticos y científicos
**Documento relacionado:** ME-007 — Arquitectura técnica detallada
**Documento relacionado:** ME-008 — Estructura del proyecto
**Documento relacionado:** ME-009 — Contrato de API
**Documento relacionado:** ME-010 — Norma de validación matemática y seguridad de entrada
**Documento relacionado:** ME-011 — Política de pruebas y validación matemática
**Documento relacionado:** ME-012 — Convenciones de código y estilo
**Documento relacionado:** ME-013 — Estrategia de ejecución en PC y dispositivos móviles

**Titular del proyecto:** BoxStone
**Identificador técnico:** kjwank

© 2026 BoxStone. Todos los derechos reservados.

---

# 1. OBJETIVO

Definir el funcionamiento general de MathEngine, identificar sus componentes principales y representar los flujos de procesamiento de ejercicios matemáticos y científicos.

# 2. ARQUITECTURA CONCEPTUAL

La solución se organiza en cinco componentes principales:

1. Presentación e interacción con el usuario.
2. API y servicios de aplicación.
3. Motores matemáticos y científicos.
4. Procesamiento y reconocimiento de imágenes.
5. Almacenamiento y persistencia.

La arquitectura técnica formal, con sus cuatro capas arquitectónicas y sus decisiones de comunicación, se define en **ME-007 — Arquitectura técnica detallada**. Este documento presenta los diagramas de nivel conceptual; ME-007 es la referencia oficial para la arquitectura.

# 3. DIAGRAMA GENERAL DE COMPONENTES

```mermaid
flowchart TB
    U["Usuario"]

    subgraph FRONT["Presentación"]
        UI["React + TypeScript"]
        EDIT["Editor matemático"]
        CAM["Cámara y galería"]
        VIEW["Resultados y gráficos"]
    end

    subgraph API["Servicios de aplicación"]
        FAST["FastAPI"]
        VAL["Validador de expresiones"]
        ROUTER["Clasificador y enrutador"]
        HIST["Servicio de historial"]
    end

    subgraph ENGINE["Motores de cálculo"]
        SYM["Cálculo simbólico"]
        NUM["Cálculo numérico"]
        PHY["Física e ingeniería"]
        VIS["Visualización"]
    end

    subgraph OCR["Procesamiento de imágenes"]
        IMG["OpenCV"]
        OCRSYS["OCR matemático"]
        LATEX["Expresión editable"]
    end

    DB[("SQLite")]

    U --> UI
    UI --> EDIT
    UI --> CAM
    UI --> VIEW

    UI <--> FAST
    FAST --> VAL
    VAL --> ROUTER

    ROUTER --> SYM
    ROUTER --> NUM
    ROUTER --> PHY

    CAM --> IMG
    IMG --> OCRSYS
    OCRSYS --> LATEX
    LATEX --> UI

    SYM --> VIS
    NUM --> VIS
    PHY --> VIS

    FAST --> HIST
    HIST <--> DB
    VIS --> FAST
    FAST --> UI
```

# 4. FLUJO DE RESOLUCIÓN MATEMÁTICA

```mermaid
flowchart TD
    A["Inicio"] --> B["Ingresar ejercicio"]
    B --> C["Validar expresión"]
    C --> D{"¿Expresión válida?"}

    D -->|No| E["Mostrar error y solicitar corrección"]
    E --> B

    D -->|Sí| F["Clasificar problema"]
    F --> G["Seleccionar motor matemático"]
    G --> H["Ejecutar cálculo"]
    H --> I["Construir explicación"]
    I --> J["Verificar resultado"]

    J --> K{"¿Verificación satisfactoria?"}
    K -->|No| L["Marcar resultado como no verificado"]
    K -->|Sí| M["Resultado verificado"]

    L --> N["Mostrar solución"]
    M --> N

    N --> O{"¿Guardar historial?"}
    O -->|Sí| P["Guardar ejercicio"]
    O -->|No| Q["Finalizar"]
    P --> Q
```

# 5. FLUJO DE RECONOCIMIENTO DE IMÁGENES

```mermaid
flowchart TD
    A["Capturar o importar fotografía"] --> B["Preprocesamiento"]
    B --> C["Recorte y corrección"]
    C --> D["Reconocimiento OCR"]
    D --> E["Conversión a expresión matemática"]
    E --> F["Mostrar expresión reconocida"]
    F --> G{"¿Interpretación correcta?"}

    G -->|No| H["Editar expresión"]
    H --> F

    G -->|Sí| I["Enviar al motor matemático"]
    I --> J["Resolver ejercicio"]
    J --> K["Mostrar procedimiento y resultado"]
```

# 6. FLUJO DE ALMACENAMIENTO

```mermaid
flowchart TD
    A["Resultado de operación"] --> B{"¿Usuario desea guardar?"}
    B -->|No| C["Finalizar sin guardar"]
    B -->|Sí| D["Preparar registro"]
    D --> E["Guardar expresión"]
    E --> F["Guardar categoría y fecha"]
    F --> G["Guardar procedimiento y resultado"]
    G --> H["Confirmar almacenamiento"]
```

# 7. PRINCIPIOS DE DISEÑO

- Separación entre interfaz, API y motores.
- Módulos independientes.
- Validación de todas las expresiones.
- No ejecutar código arbitrario.
- Procesamiento local siempre que sea viable.
- Resultados exactos y aproximados claramente diferenciados.
- Registro de errores y resultados no verificados.
- Capacidad de incorporar nuevos motores sin modificar toda la aplicación.

Estos principios se desarrollan formalmente en **ME-007 — Arquitectura técnica detallada**, sección 2, que es la referencia oficial. Este documento los enumera como síntesis conceptual de los diagramas presentados.

# 8. EJECUCIÓN MULTIPLATAFORMA

La estrategia de ejecución en PC y dispositivos móviles se establece en **ME-013 — Estrategia de ejecución en PC y dispositivos móviles**.

ME-013 resuelve las alternativas que este documento dejó planteadas originalmente, mediante la adopción de la **Alternativa A** para la Etapa 1 (backend local en PC y frontend PWA, con acceso desde móviles por red local) y el establecimiento de la ejecución autónoma en dispositivos móviles como objetivo futuro (sección 10.1 de ME-013).

Este documento no reabre ni redefine esa decisión. Cualquier consulta sobre modalidades de ejecución, funcionamiento sin conexión o distribución deberá remitirse a ME-013.

# 9. ESTADO DEL DOCUMENTO

**Estado actual:** Aprobado.

Este documento ha sido revisado y aprobado por BoxStone y constituye la referencia oficial de los diagramas y del diseño general de MathEngine.

Los diagramas presentados son de nivel conceptual. Los contratos definitivos de API se establecen en ME-009; la estructura del código se establece en ME-008; la arquitectura formal se establece en ME-007.

Las modificaciones posteriores deberán registrarse en el control de versiones y en `CHANGELOG.md`.

# 10. CONTROL DE VERSIONES

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 1.0.0 | 10/11/2026 | Elaboración del diseño general y diagramas de MathEngine. |
| 1.1.0 | 10/11/2026 | Remisión de la sección 8 (ejecución multiplataforma) a ME-013; remisión de la arquitectura conceptual a ME-007; unificación del estado del documento a Aprobado; actualización de referencias cruzadas en el encabezado. |

---

**BOXSTONE**
Titular y responsable del proyecto MathEngine.

© 2026 BoxStone. Todos los derechos reservados.