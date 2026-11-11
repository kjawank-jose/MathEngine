# BOXSTONE
# MathEngine — DISEÑO FUNCIONAL Y ESPECIFICACIÓN DETALLADA DE MÓDULOS

**Código:** ME-005
**Versión:** 0.2.0
**Fecha:** 10 de noviembre de 2026
**Estado:** Aprobado
**Fecha de aprobación:** 10 de noviembre de 2026
**Documento relacionado:** ME-001 — Anteproyecto de software
**Documento relacionado:** ME-002 — Diseño general y diagramas
**Documento relacionado:** ME-003 — Especificación de requisitos
**Documento relacionado:** ME-004 — Casos de uso y diagramas de interacción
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

# 1. PROPÓSITO

Definir el funcionamiento interno de los módulos de MathEngine, sus responsabilidades, entradas, procesos, resultados, validaciones y relaciones con otros componentes.

Este documento servirá como referencia para las siguientes etapas de diseño técnico, organización del código y desarrollo.

Su objetivo es evitar que los módulos se implementen de manera aislada o con comportamientos inconsistentes.

# 2. PRINCIPIOS DEL DISEÑO FUNCIONAL

Todos los módulos deberán respetar los siguientes principios:

1. Responsabilidad definida: cada módulo debe tener una función claramente delimitada.
2. Independencia: los módulos deberán poder evolucionar sin afectar innecesariamente a los demás.
3. Interoperabilidad: deberán intercambiar información mediante estructuras definidas.
4. Validación previa: ninguna operación matemática deberá comenzar con entradas inválidas.
5. Trazabilidad: los procesos deberán permitir identificar cómo se obtuvo un resultado.
6. Precisión: distinguir resultados exactos, aproximados y no verificados.
7. Explicabilidad: presentar procedimientos comprensibles cuando exista un método explicativo disponible.
8. Eficiencia: controlar el consumo de memoria, almacenamiento y procesamiento.
9. Seguridad: no ejecutar código arbitrario proporcionado por el usuario.
10. Extensibilidad: permitir incorporar nuevos módulos matemáticos y científicos.

# 3. ORGANIZACIÓN FUNCIONAL

MathEngine se organizará en cinco grupos funcionales.

| Grupo | Responsabilidad |
|---|---|
| GF-01. Entrada y validación | Recibir, interpretar y validar los problemas. |
| GF-02. Procesamiento matemático | Resolver operaciones y problemas científicos. |
| GF-03. Explicación y visualización | Explicar procedimientos y representar resultados. |
| GF-04. Aplicaciones y experimentación | Biblioteca de problemas y simulaciones de ingeniería. |
| GF-05. Gestión de información | Historial, exportación y configuración. |

# 4. FLUJO FUNCIONAL COMÚN

Todos los módulos de resolución deberán integrarse al siguiente proceso general:

1. Recibir la solicitud.
2. Identificar el tipo de entrada.
3. Validar estructura, datos, variables y condiciones.
4. Informar inmediatamente cualquier error de entrada.
5. Identificar el módulo matemático correspondiente.
6. Preparar los datos para el procesamiento.
7. Ejecutar el procedimiento matemático.
8. Evaluar el resultado y su estado de verificación.
9. Generar la explicación cuando esté disponible.
10. Generar visualizaciones cuando sean solicitadas.
11. Presentar el resultado al usuario.
12. Registrar la operación cuando corresponda.

**Regla fundamental:** la validación debe realizarse antes del procesamiento. Si la entrada es incorrecta, el sistema debe informar el error sin intentar resolver el ejercicio. El modelo de validación en capas se establece en **ME-010 — Norma de validación matemática y seguridad de entrada**, sección 4.

Si la entrada es válida pero el problema no tiene solución, presenta condiciones incompatibles o el motor no puede resolverlo, el sistema debe informar el resultado de esa evaluación conforme a los códigos de error de ME-010, sección 9.

# 5. ESPECIFICACIÓN FUNCIONAL DE LOS MÓDULOS PRINCIPALES

## 5.1. GF-01 — Entrada y validación

### ME-F01 — Módulo de entrada matemática

**Objetivo:** recibir expresiones y problemas matemáticos introducidos por el usuario.

**Entradas:**
- Expresiones matemáticas.
- Ecuaciones.
- Sistemas de ecuaciones.
- Funciones.
- Enunciados de problemas.
- Variables y parámetros.
- Condiciones iniciales.

**Procesamiento:**
- Identificar el formato de entrada.
- Interpretar símbolos y operadores.
- Identificar variables.
- Preparar una representación interna.
- Comprobar que la estructura pueda procesarse.

**Salidas:**
- Entrada matemática estructurada.
- Lista de variables identificadas.
- Información de validación.
- Mensajes de error cuando corresponda.

**Dependencias:** interfaz de usuario y validador matemático.

**Validación:** se realiza conforme a ME-010 (modelo en capas, listas blancas de símbolos, funciones y operaciones).

### ME-F02 — Módulo de reconocimiento OCR

**Objetivo:** convertir imágenes que contienen expresiones matemáticas en entradas procesables.

**Entradas:**
- Fotografías.
- Capturas de pantalla.
- Imágenes de documentos.
- Imágenes de ejercicios escritos.

**Procesamiento:**
- Comprobar el formato del archivo.
- Evaluar la calidad de la imagen.
- Detectar regiones con contenido matemático.
- Reconocer símbolos y expresiones.
- Convertir el reconocimiento a una representación matemática.
- Identificar posibles ambigüedades.

**Salidas:**
- Expresión reconocida.
- Información sobre el reconocimiento.
- Elementos que requieren corrección.
- Advertencias sobre la calidad de la imagen.

**Regla:** el reconocimiento OCR no debe considerarse infalible. El usuario deberá poder revisar y corregir la expresión antes de resolverla.

**Validación:** la expresión reconocida se valida conforme a ME-010 antes de iniciar cualquier cálculo.

## 5.2. GF-02 — Procesamiento matemático

### ME-F03 — Motor matemático central

**Objetivo:** coordinar la resolución de operaciones y problemas matemáticos.

**Entradas:**
- Expresión validada.
- Tipo de operación.
- Variables.
- Parámetros.
- Condiciones y restricciones.

**Procesamiento:**
- Identificar el módulo especializado.
- Preparar la operación.
- Ejecutar el cálculo.
- Recibir los resultados.
- Gestionar errores de procesamiento.
- Entregar los resultados a los módulos de explicación y visualización.

**Salidas:**
- Resultado matemático.
- Estado de procesamiento.
- Información de precisión.
- Datos para la explicación.
- Datos para la visualización.

**Dependencias:** módulos matemáticos especializados y validador.

**Control de recursos:** la ejecución se sujeta a los límites de tiempo y memoria definidos en ME-010, sección 7.

### ME-F04 — Módulos matemáticos especializados

Cada módulo matemático tendrá una responsabilidad específica.

| Código | Módulo | Función principal |
|---|---|---|
| ME-M01 | Álgebra y fundamentos | Operaciones, expresiones, ecuaciones y sistemas. |
| ME-M02 | Cálculo diferencial | Límites, derivadas y aplicaciones. |
| ME-M03 | Cálculo integral | Integrales y aplicaciones. |
| ME-M06 | Álgebra lineal | Matrices, vectores, determinantes y sistemas lineales. |

Estos módulos corresponden a las primeras áreas prioritarias de implementación (Etapa A de ME-006).

Cada uno deberá definir:
- Operaciones admitidas.
- Tipos de entrada.
- Restricciones matemáticas.
- Métodos de resolución.
- Resultados esperados.
- Casos especiales.
- Errores posibles.
- Métodos de verificación.
- Ejercicios didácticos.
- Aplicaciones de ingeniería.

Los módulos restantes del catálogo ME-006 deberán incorporarse siguiendo el mismo estándar.

## 5.3. GF-03 — Explicación y visualización

### ME-F05 — Motor de explicación matemática

**Objetivo:** explicar cómo se obtiene un resultado.

**Entradas:**
- Problema validado.
- Método utilizado.
- Operaciones intermedias.
- Resultado.
- Información matemática complementaria.

**Procesamiento:**
- Identificar el procedimiento.
- Organizar los pasos.
- Explicar las fórmulas.
- Describir las transformaciones.
- Interpretar el resultado.
- Señalar las condiciones de aplicación.

**Salidas:**
- Procedimiento paso a paso.
- Fórmulas utilizadas.
- Explicaciones.
- Interpretación matemática.

**Regla:** no deberá inventar pasos ni afirmar que se ha demostrado un procedimiento cuando solamente se dispone de un resultado calculado.

### ME-F06 — Motor de visualización

**Objetivo:** representar gráficamente funciones, ecuaciones y resultados científicos.

**Entradas:**
- Función o modelo.
- Variables independientes.
- Intervalos.
- Parámetros.
- Datos calculados.

**Procesamiento:**
- Identificar el tipo de representación.
- Determinar los rangos.
- Generar los puntos necesarios.
- Construir la representación gráfica.
- Permitir modificaciones de parámetros.

**Salidas:**
- Gráficas.
- Curvas.
- Representaciones comparativas.
- Datos para interacción visual.

**Regla:** las gráficas deberán generarse bajo demanda, evitando almacenar archivos innecesarios.

## 5.4. GF-04 — Aplicaciones y experimentación

### ME-F07 — Biblioteca de problemas resueltos

**Objetivo:** ofrecer problemas matemáticos y científicos organizados para el aprendizaje.

**Información de cada problema:**
- Identificador.
- Título.
- Área de conocimiento.
- Tema y subtema.
- Nivel de dificultad.
- Enunciado.
- Datos y unidades.
- Variables.
- Modelo matemático.
- Desarrollo.
- Resultado.
- Interpretación.
- Verificación.
- Limitaciones.
- Etiquetas de búsqueda.

**Funciones:**
- Consultar.
- Buscar.
- Filtrar.
- Clasificar.
- Visualizar soluciones.
- Acceder a simulaciones relacionadas.

**Regla:** se priorizará almacenar información estructurada y generar las representaciones gráficas cuando sean necesarias.

### ME-F08 — Laboratorio de simulación

**Objetivo:** permitir que el usuario experimente con modelos matemáticos aplicados a fenómenos de ingeniería.

**Entradas:**
- Modelo matemático.
- Variables.
- Parámetros.
- Condiciones iniciales.
- Intervalos de simulación.

**Procesamiento:**
- Validar los parámetros.
- Construir el escenario.
- Ejecutar el modelo.
- Calcular resultados.
- Generar datos para gráficas.
- Comparar escenarios.
- Interpretar los cambios.

**Salidas:**
- Resultados numéricos.
- Gráficas.
- Comparaciones.
- Explicaciones del comportamiento.

**Ejemplos iniciales:**
- Llenado y vaciado de tanques.
- Deformación de vigas.
- Carga y descarga de condensadores.
- Movimiento de motores.
- Análisis educativo de señales biomédicas.

**Regla:** cada simulación deberá explicar las hipótesis, las unidades, las condiciones y las limitaciones del modelo.

## 5.5. GF-05 — Gestión de información

### ME-F09 — Historial de operaciones

**Objetivo:** permitir recuperar operaciones anteriores.

**Información registrada:**
- Fecha y hora.
- Entrada original.
- Módulo utilizado.
- Parámetros relevantes.
- Resultado.
- Estado de procesamiento.
- `trace_id` (conforme a ME-009 y ME-010).
- Información necesaria para reconstruir la consulta.

**Funciones:**
- Consultar.
- Buscar.
- Filtrar.
- Recuperar.
- Eliminar registros según las opciones disponibles.

**Criterio de almacenamiento:** guardar principalmente información estructurada, evitando duplicar imágenes y archivos cuando no sea necesario.

### ME-F10 — Exportación de resultados

**Objetivo:** permitir guardar y compartir los resultados.

**Información exportable:**
- Enunciado.
- Datos.
- Fórmulas.
- Procedimiento.
- Resultado.
- Unidades.
- Gráficas, cuando corresponda.
- Interpretación.

**Formatos candidatos:**
- PDF.
- Texto.
- Imagen de gráfica.

Los formatos definitivos se determinarán durante el diseño técnico.

# 6. ESTRUCTURA DE INTERCAMBIO DE DATOS

La estructura oficial de entrada y salida de las operaciones se define en **ME-009 — Contrato de API**, sección 4 (estructura uniforme de respuesta) y sección 8 (estructura de `data` por tipo de operación).

Este documento no duplica ni redefine esa estructura. Cualquier consulta sobre los campos de una solicitud o de una respuesta, sus tipos o sus nombres definitivos deberá remitirse a ME-009.

# 7. ESTADOS DE PROCESAMIENTO Y CLASIFICACIÓN DE RESULTADOS

La clasificación oficial de resultados y de errores se establece en:

- **ME-009 — Contrato de API**, sección 4 (estructura uniforme de respuesta, con los campos `ok`, `data`, `error`, `warnings`, `trace_id`) y sección 5 (códigos de estado HTTP).
- **ME-010 — Norma de validación matemática y seguridad de entrada**, sección 9 (clasificación uniforme de errores).

Los estados conceptuales de procesamiento (recibido, validando, procesando, completado, sin solución, no soportado, error de procesamiento, tiempo excedido) que este documento describía originalmente quedan **sustituidos** por la clasificación oficial de errores de ME-010, que es la referencia vigente y verificable.

# 8. GESTIÓN DE ERRORES

La gestión oficial de errores se define en **ME-010 — Norma de validación matemática y seguridad de entrada**, sección 9, con los siguientes grupos de códigos:

| Grupo | Códigos | Naturaleza |
|-------|---------|------------|
| Entrada | E-ENT-01 a E-ENT-06 | Errores de entrada (formato, tamaño, caracteres, sintaxis, función y símbolo). |
| Dominio | E-DOM-01 | Condiciones de dominio no declaradas. |
| Cálculo | E-CAL-01 a E-CAL-05 | Tiempo, memoria, ausencia de solución, resultado no verificable, error interno. |
| Sistema | E-SIS-01 | Módulo no disponible. |

La correspondencia entre estos códigos y los códigos de estado HTTP se establece en ME-009, sección 5.

Los errores de entrada se comunicarán inmediatamente. Los errores derivados del procesamiento se comunicarán cuando se conozca su resultado, conforme a la estructura uniforme de ME-009.

# 9. RELACIÓN ENTRE LOS MÓDULOS

La organización funcional propuesta es:

```mermaid
flowchart TD
    A[Interfaz de usuario] --> B[Entrada matemática]
    A --> C[Reconocimiento OCR]

    B --> D[Validación]
    C --> D

    D -->|Entrada inválida| E[Informar error]
    D -->|Entrada válida| F[Motor matemático central]

    F --> G[Módulos matemáticos]
    G --> H[Resultados]

    H --> I[Motor de explicación]
    H --> J[Motor de visualización]
    H --> K[Historial]
    H --> L[Exportación]

    M[Biblioteca de problemas] --> F
    M --> N[Laboratorio de simulación]
    N --> F
    N --> J

    I --> O[Presentación de resultados]
    J --> O
    K --> O
    L --> O
```

# 10. CRITERIOS GENERALES DE ACEPTACIÓN

Un módulo podrá considerarse funcionalmente definido cuando:

1. Tenga un objetivo claramente establecido.
2. Sus entradas estén identificadas.
3. Sus salidas estén definidas.
4. Sus validaciones estén documentadas.
5. Sus errores estén contemplados.
6. Se conozcan sus dependencias.
7. Existan casos de prueba previstos.
8. Se hayan identificado sus limitaciones.
9. Se encuentre relacionado con los requisitos correspondientes.
10. Su comportamiento sea coherente con los principios generales de MathEngine.

La verificación de estos criterios se realiza conforme a **ME-011 — Política de pruebas y validación matemática**, que define los niveles de prueba y la definición de módulo terminado.

# 11. DECISIONES PENDIENTES

Los siguientes aspectos fueron evaluados y se consideran resueltos por los documentos indicados:

| Aspecto | Estado | Documento que lo resuelve |
|---------|--------|---------------------------|
| Nivel de detalle de las operaciones de cada módulo | Pendiente | Se definirá en el diseño detallado por módulo |
| Estructura definitiva de intercambio de datos | **Resuelto** | ME-009 |
| Límites de procesamiento | **Resuelto** | ME-010 (sección 7) |
| Organización de los métodos explicativos | Pendiente | Se definirá en el diseño del motor de explicación |
| Criterios de verificación matemática | **Resuelto** | ME-010 (sección 8) y ME-011 |
| Selección definitiva de tecnologías | **Resuelto** | ME-007 |
| Arquitectura de ejecución local y móvil | **Resuelto** | ME-013 |
| Mecanismos de persistencia | **Resuelto** | ME-007 (sección 8) y ME-008 |
| Formatos de exportación | Pendiente | Se definirán en el diseño técnico |
| Priorización definitiva de los módulos de la primera versión | Pendiente | Se definirá en la planificación de versiones |

Los aspectos marcados como pendientes se resolverán en las etapas correspondientes y se registrarán en `CHANGELOG.md` cuando se cierren.

# 12. CONTROL DE VERSIONES

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 0.1.0 | 10/11/2026 | Primera propuesta de diseño funcional y especificación de módulos. |
| 0.2.0 | 10/11/2026 | Remisión de la estructura de intercambio de datos (sección 6) a ME-009; remisión de los estados de procesamiento (sección 7) a ME-009 y ME-010; remisión de la gestión de errores (sección 8) a ME-010; ampliación de referencias cruzadas en el encabezado; actualización de la sección 11 con el estado de cada decisión pendiente; unificación del estado del documento a Aprobado. |

# 13. ESTADO DEL DOCUMENTO

**Estado actual:** Aprobado.

Este documento ha sido revisado y aprobado por BoxStone y constituye la referencia oficial del diseño funcional y de la especificación detallada de módulos de MathEngine.

Las modificaciones posteriores deberán registrarse en el control de versiones y en `CHANGELOG.md`.

---

**BOXSTONE**
Titular y responsable del proyecto MathEngine.

© 2026 BoxStone. Todos los derechos reservados.