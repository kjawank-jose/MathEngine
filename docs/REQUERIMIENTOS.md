# BOXSTONE
# MathEngine — ESPECIFICACIÓN DE REQUISITOS FUNCIONALES Y NO FUNCIONALES

**Código:** ME-003
**Versión:** 0.2.0
**Fecha:** 10 de noviembre de 2026
**Estado:** Aprobado
**Fecha de aprobación:** 10 de noviembre de 2026
**Documento relacionado:** ME-001 — Anteproyecto de software
**Documento relacionado:** ME-002 — Diseño general y diagramas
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

# 1. PROPÓSITO

El presente documento establece los requisitos funcionales y no funcionales de MathEngine.

Su finalidad es definir qué deberá hacer el sistema, cómo deberá responder ante las operaciones del usuario y cuáles serán las condiciones mínimas de calidad, seguridad, rendimiento y usabilidad.

Estos requisitos servirán como referencia para:

- Diseñar la arquitectura técnica.
- Definir los componentes del software.
- Establecer criterios de aceptación.
- Elaborar los casos de prueba.
- Controlar el alcance del desarrollo.
- Verificar que la implementación responda a los objetivos del proyecto.

# 2. ALCANCE DEL SISTEMA

MathEngine será una plataforma de resolución matemática y científica orientada al aprendizaje y a las aplicaciones de ingeniería.

Permitirá ingresar problemas matemáticos, procesarlos, presentar procedimientos de resolución, visualizar resultados y estudiar fenómenos mediante modelos matemáticos.

El sistema deberá contemplar:

1. Resolución matemática.
2. Explicación paso a paso.
3. Representación gráfica.
4. Biblioteca de problemas resueltos.
5. Simulación y experimentación matemática.
6. Reconocimiento de ejercicios mediante imágenes.
7. Historial de operaciones.
8. Aplicaciones científicas y de ingeniería.
9. Uso desde PC y dispositivos móviles.
10. Gestión eficiente de los recursos del dispositivo.

# 3. ACTORES DEL SISTEMA

Se identifican inicialmente los siguientes actores:

| Código | Actor | Descripción |
|---|---|---|
| ACT-01 | Usuario | Persona que utiliza las funciones matemáticas de MathEngine. |
| ACT-02 | Estudiante | Usuario orientado al aprendizaje y resolución de ejercicios. |
| ACT-03 | Docente | Usuario que consulta, utiliza y organiza material didáctico. |
| ACT-04 | Administrador | Responsable de gestionar los contenidos y configuraciones del sistema. |
| ACT-05 | Motor matemático | Componente interno encargado de ejecutar cálculos y operaciones. |

Los perfiles de estudiante y docente representan tipos de usuario. Su diferenciación mediante cuentas y permisos será evaluada durante el diseño detallado.

# 4. REQUISITOS FUNCIONALES

Los requisitos funcionales describen las operaciones que deberá ofrecer MathEngine.

## 4.1. Gestión de entradas matemáticas

**RF-001 — Ingreso de expresiones matemáticas**

El sistema deberá permitir ingresar expresiones, ecuaciones y problemas mediante texto.

**RF-002 — Reconocimiento de expresiones**

El sistema deberá interpretar la notación matemática admitida y validar la estructura de las expresiones ingresadas.

**RF-003 — Validación de datos**

El sistema deberá identificar entradas incompletas, expresiones inválidas y datos incompatibles antes de ejecutar los cálculos.

**RF-004 — Reconocimiento mediante imágenes**

El sistema deberá permitir cargar imágenes que contengan ejercicios matemáticos y procesarlas mediante un componente de reconocimiento OCR.

El usuario deberá poder revisar y corregir el contenido reconocido antes de iniciar la resolución.

## 4.2. Motor de resolución matemática

**RF-005 — Resolución de operaciones**

El sistema deberá resolver operaciones aritméticas y algebraicas compatibles con sus módulos implementados.

**RF-006 — Resolución de ecuaciones**

El sistema deberá resolver ecuaciones y sistemas de ecuaciones según los métodos disponibles.

**RF-007 — Cálculo diferencial e integral**

El sistema deberá permitir realizar operaciones de cálculo diferencial e integral.

**RF-008 — Resolución de problemas avanzados**

El sistema deberá incorporar progresivamente los métodos matemáticos definidos en ME-006.

**RF-009 — Métodos de resolución**

Cuando existan diferentes métodos válidos, el sistema deberá permitir seleccionar o presentar alternativas de resolución cuando estas estén implementadas.

**RF-010 — Resultados exactos y aproximados**

El sistema deberá distinguir entre resultados exactos y aproximaciones numéricas.

**RF-011 — Control de errores**

El sistema deberá identificar situaciones en las que no pueda obtener una solución válida y comunicar claramente la causa cuando sea posible.

## 4.3. Explicación y presentación de resultados

**RF-012 — Desarrollo paso a paso**

El sistema deberá presentar el procedimiento matemático de manera ordenada y comprensible.

**RF-013 — Explicación de fórmulas**

El sistema deberá explicar el significado de las fórmulas utilizadas y las condiciones bajo las cuales son aplicables.

**RF-014 — Identificación de variables**

El sistema deberá identificar las variables, parámetros y constantes relevantes.

**RF-015 — Presentación de unidades**

En los problemas que involucren magnitudes físicas, el sistema deberá presentar las unidades correspondientes.

**RF-016 — Verificación de resultados**

Cuando sea técnicamente posible, el sistema deberá comprobar los resultados mediante sustitución, métodos alternativos o verificaciones numéricas.

**RF-017 — Interpretación de resultados**

En los problemas aplicados, el sistema deberá explicar el significado matemático y práctico de los resultados obtenidos.

## 4.4. Visualización matemática

**RF-018 — Generación de gráficas**

El sistema deberá generar representaciones gráficas de funciones y relaciones matemáticas compatibles.

**RF-019 — Visualización multidimensional**

El sistema deberá incorporar progresivamente representaciones bidimensionales y tridimensionales.

**RF-020 — Comparación gráfica**

El sistema deberá permitir comparar funciones, resultados o escenarios cuando el módulo correspondiente lo admita.

**RF-021 — Generación bajo demanda**

Las gráficas deberán generarse cuando sean solicitadas o necesarias, evitando almacenar permanentemente representaciones que puedan calcularse nuevamente.

## 4.5. Biblioteca de problemas resueltos

**RF-022 — Consulta de problemas**

El sistema deberá permitir consultar problemas organizados por módulo, tema y subtema.

**RF-023 — Clasificación de problemas**

El sistema deberá identificar la categoría del problema: didáctico, situación real, experimental o simulación.

**RF-024 — Clasificación por dificultad**

El sistema deberá permitir clasificar los problemas según los cinco niveles definidos en ME-006.

**RF-025 — Presentación estructurada**

El sistema deberá presentar los problemas con sus enunciados, datos, variables, ecuaciones, procedimientos, resultados y verificaciones cuando correspondan.

**RF-026 — Relación entre problemas y módulos**

El sistema deberá relacionar cada problema con los módulos y conceptos matemáticos que utiliza.

**RF-027 — Consulta de aplicaciones de ingeniería**

El sistema deberá permitir encontrar problemas relacionados con distintas áreas de ingeniería.

## 4.6. Laboratorio de simulación y experimentación

**RF-028 — Selección de modelos**

El sistema deberá permitir seleccionar modelos matemáticos disponibles para simulación.

**RF-029 — Modificación de parámetros**

El usuario deberá poder modificar variables y parámetros dentro de los rangos definidos para cada modelo.

**RF-030 — Ejecución de simulaciones**

El sistema deberá ejecutar simulaciones de acuerdo con los modelos implementados.

**RF-031 — Visualización de cambios**

El sistema deberá mostrar los efectos de los cambios de parámetros mediante resultados numéricos y representaciones gráficas.

**RF-032 — Comparación de escenarios**

El sistema deberá permitir comparar diferentes configuraciones de un mismo modelo.

**RF-033 — Explicación del fenómeno**

El sistema deberá explicar qué representa el modelo, qué significan sus parámetros y cuáles son sus limitaciones.

## 4.7. Historial y gestión de información

**RF-034 — Registro de operaciones**

El sistema deberá permitir registrar las operaciones realizadas por el usuario cuando esta función esté habilitada.

**RF-035 — Consulta del historial**

El usuario deberá poder consultar sus operaciones anteriores.

**RF-036 — Organización del historial**

El sistema deberá permitir organizar los registros por fecha, módulo y tipo de operación.

**RF-037 — Eliminación de registros**

El usuario deberá poder eliminar los registros de su historial.

**RF-038 — Exportación de resultados**

El sistema deberá permitir exportar determinados resultados y procedimientos en formatos que se definan durante el diseño técnico.

# 5. REQUISITOS NO FUNCIONALES

Los requisitos no funcionales establecen las condiciones de calidad que deberá cumplir MathEngine.

## 5.1. Rendimiento

**RNF-001 — Tiempo de respuesta**

Las operaciones matemáticas comunes deberán responder en tiempos adecuados para una experiencia interactiva.

Las operaciones complejas podrán requerir mayor tiempo de procesamiento, el cual deberá comunicarse al usuario cuando corresponda.

**RNF-002 — Uso de recursos**

El sistema deberá procurar un consumo eficiente de memoria, procesador y almacenamiento.

**RNF-003 — Procesamiento de operaciones complejas**

Las operaciones que requieran mayor capacidad de cálculo deberán contar con mecanismos de control para evitar bloqueos del sistema.

## 5.2. Compatibilidad

**RNF-004 — Compatibilidad con PC**

El sistema deberá funcionar en entornos de escritorio compatibles con las tecnologías seleccionadas.

**RNF-005 — Compatibilidad móvil**

La interfaz deberá adaptarse a dispositivos móviles y diferentes tamaños de pantalla.

**RNF-006 — Diseño adaptable**

La presentación deberá conservar legibilidad, accesibilidad y funcionalidad en los distintos dispositivos.

## 5.3. Usabilidad

**RNF-007 — Interfaz comprensible**

La interfaz deberá ser clara, ordenada y fácil de utilizar.

**RNF-008 — Presentación matemática**

Las fórmulas, ecuaciones y resultados deberán presentarse mediante notación matemática legible.

**RNF-009 — Orientación educativa**

Las explicaciones deberán priorizar la comprensión del procedimiento y no limitarse a mostrar resultados.

## 5.4. Seguridad

**RNF-010 — Validación de entradas**

Toda entrada deberá validarse antes de ser procesada.

**RNF-011 — Ejecución controlada**

El sistema no deberá ejecutar código arbitrario proporcionado por el usuario.

**RNF-012 — Protección de información**

Los datos privados y las configuraciones sensibles deberán protegerse adecuadamente.

**RNF-013 — Control de recursos**

El procesamiento deberá contar con límites razonables de tiempo, memoria y complejidad.

## 5.5. Confiabilidad matemática y científica

**RNF-014 — Precisión**

Los cálculos deberán utilizar métodos y bibliotecas matemáticas apropiados para cada operación.

**RNF-015 — Trazabilidad**

Los procedimientos deberán permitir identificar las fórmulas y métodos utilizados.

**RNF-016 — Transparencia**

El sistema deberá distinguir entre resultados demostrados, aproximaciones numéricas y modelos sujetos a hipótesis.

**RNF-017 — Consistencia dimensional**

En problemas físicos, deberá comprobarse la compatibilidad de unidades cuando corresponda.

**RNF-018 — Limitaciones**

Los modelos científicos y de ingeniería deberán documentar sus supuestos y limitaciones.

## 5.6. Mantenimiento y evolución

**RNF-019 — Modularidad**

El software deberá organizarse en componentes independientes y reutilizables.

**RNF-020 — Extensibilidad**

Deberá ser posible incorporar nuevos módulos matemáticos sin alterar innecesariamente los existentes.

**RNF-021 — Documentación**

Los componentes y cambios relevantes deberán contar con documentación técnica.

**RNF-022 — Pruebas**

Cada módulo deberá disponer de pruebas que permitan comprobar su comportamiento.

## 5.7. Economía y autonomía tecnológica

**RNF-023 — Preferencia por herramientas gratuitas**

Se priorizarán tecnologías de código abierto y sin costos de licencia.

**RNF-024 — Servicios externos**

No se incorporarán servicios comerciales, APIs de pago ni infraestructura de pago sin evaluación y autorización expresa del titular del proyecto.

**RNF-025 — Procesamiento local**

Se priorizará el procesamiento local cuando sea técnicamente viable.

**RNF-026 — Eficiencia de almacenamiento**

Se evitará conservar archivos y datos redundantes innecesarios.

# 6. REQUISITOS DE CALIDAD DE LOS PROBLEMAS APLICADOS

Los problemas orientados a ingeniería deberán cumplir criterios adicionales.

**RCA-001 — Contexto**

Cada problema deberá identificar la situación o fenómeno que pretende estudiar.

**RCA-002 — Datos y condiciones**

Deberá presentar los datos conocidos, variables, unidades y condiciones iniciales o de frontera cuando correspondan.

**RCA-003 — Fundamento del modelo**

Deberá explicar el fundamento matemático y científico de las ecuaciones utilizadas.

**RCA-004 — Procedimiento**

Deberá presentar el desarrollo matemático de forma ordenada.

**RCA-005 — Interpretación**

Deberá explicar el significado de los resultados dentro del contexto de ingeniería.

**RCA-006 — Representación**

Deberá incorporar gráficos o visualizaciones cuando contribuyan a la comprensión.

**RCA-007 — Experimentación**

Cuando el problema admita simulación, deberá permitir estudiar cambios de parámetros.

**RCA-008 — Verificación**

Deberá incluir comprobaciones y señalar los supuestos y limitaciones del modelo.

# 7. REQUISITOS DE DISPONIBILIDAD Y FUNCIONAMIENTO SIN CONEXIÓN

**RNF-027 — Funcionamiento local**

Las funciones que puedan ejecutarse localmente deberán procurar independencia de servicios externos.

**RNF-028 — Dependencia de conexión**

El sistema deberá identificar las funciones que requieren conexión de red y diferenciarlas de las disponibles localmente.

**RNF-029 — Compatibilidad de ejecución**

La arquitectura de ejecución en PC y dispositivos móviles, así como el alcance del funcionamiento sin conexión, se establecen en **ME-013 — Estrategia de ejecución en PC y dispositivos móviles**.

Este requisito se considera resuelto por ME-013, que adopta la Alternativa A (backend local en PC y frontend PWA) para la Etapa 1 y establece el objetivo futuro de ejecución autónoma en dispositivos móviles.

Cualquier consulta sobre disponibilidad, funcionamiento sin conexión o modalidades de ejecución deberá remitirse a ME-013.

# 8. PRIORIDAD DE LOS REQUISITOS

Se utilizará la siguiente clasificación:

| Prioridad | Significado |
|---|---|
| P0 | Indispensable para la primera versión funcional. |
| P1 | Importante para ampliar las capacidades del sistema. |
| P2 | Evolución futura o funcionalidad especializada. |

La asignación individual de prioridades se realizará durante la planificación de versiones y la definición de los casos de uso.

# 9. CRITERIOS GENERALES DE ACEPTACIÓN

Una funcionalidad podrá considerarse aceptada cuando:

1. Cumpla el requisito correspondiente.
2. Disponga de pruebas satisfactorias.
3. Presente resultados coherentes con los casos de referencia.
4. Gestione adecuadamente las entradas inválidas.
5. No genere errores críticos.
6. Cuente con documentación suficiente.
7. Respete las restricciones de seguridad y recursos.

Para funcionalidades científicas y de ingeniería también se deberá comprobar:

8. La validez del modelo utilizado.
9. La coherencia de unidades.
10. La interpretación de los resultados.
11. La documentación de las limitaciones.

La verificación de estos criterios se realiza conforme a **ME-011 — Política de pruebas y validación matemática**.

# 10. TRAZABILIDAD DOCUMENTAL

Los requisitos deberán relacionarse con los documentos y componentes que les dan origen.

| Documento | Relación |
|---|---|
| ME-001 | Objetivos y alcance general del proyecto. |
| ME-002 | Arquitectura conceptual y diagramas. |
| ME-004 | Casos de uso que materializan los requisitos funcionales. |
| ME-005 | Diseño funcional de los módulos. |
| ME-006 | Módulos matemáticos y componentes transversales. |
| ME-007 | Arquitectura técnica detallada. |
| ME-008 | Estructura del proyecto. |
| ME-009 | Contrato de API (interfaz de los requisitos funcionales). |
| ME-010 | Validación matemática y seguridad de entrada. |
| ME-011 | Política de pruebas y criterios de aceptación. |
| ME-012 | Convenciones de código. |
| ME-013 | Estrategia de ejecución y funcionamiento sin conexión. |

Durante las siguientes etapas se elaborará una matriz que relacione cada requisito con:

- Componente responsable.
- Caso de uso.
- Diseño técnico.
- Prueba correspondiente.
- Versión en la que se implementa.

# 11. ASPECTOS PENDIENTES DE DEFINICIÓN

Los siguientes aspectos fueron evaluados y se consideran resueltos por los documentos indicados:

| Aspecto | Estado | Documento que lo resuelve |
|---------|--------|---------------------------|
| Priorización individual de requisitos | Pendiente | Se definirá en la planificación de versiones |
| Definición de perfiles y permisos de usuario | Pendiente | Se evaluará en el diseño detallado |
| Formatos de exportación | Pendiente | Se definirán en el diseño técnico |
| Requisitos de rendimiento medibles | Pendiente | Se definirán en ME-011 |
| Política de almacenamiento del historial | Pendiente | Se definirá junto con ME-T03 |
| Requisitos específicos de accesibilidad | Pendiente | Se definirán en el diseño de interfaz |
| Arquitectura de funcionamiento sin conexión | **Resuelto** | ME-013 |
| Alcance de la primera versión funcional | Pendiente | Se definirá en la planificación de versiones |
| Criterios cuantitativos de precisión y validación matemática | **Resuelto** | ME-010 y ME-011 |
| Estrategia de pruebas para problemas científicos y modelos de ingeniería | **Resuelto** | ME-011 |

Los aspectos marcados como pendientes se resolverán en las etapas correspondientes y se registrarán en `CHANGELOG.md` cuando se cierren.

# 12. CONTROL DE VERSIONES

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 0.1.0 | 10/11/2026 | Primera propuesta de requisitos funcionales y no funcionales. |
| 0.2.0 | 10/11/2026 | Remisión de RNF-029 a ME-013; actualización de la sección 11 con el estado de cada aspecto pendiente; ampliación de la trazabilidad documental (sección 10); actualización de referencias cruzadas en el encabezado; unificación del estado del documento a Aprobado. |

# 13. ESTADO DEL DOCUMENTO

**Estado actual:** Aprobado.

Este documento ha sido revisado y aprobado por BoxStone y constituye la referencia oficial de requisitos funcionales y no funcionales de MathEngine.

Las modificaciones posteriores deberán registrarse en el control de versiones y en `CHANGELOG.md`.

---

**BOXSTONE**
Titular y responsable del proyecto MathEngine.

© 2026 BoxStone. Todos los derechos reservados.