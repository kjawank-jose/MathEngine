# BOXSTONE
# MathEngine — CASOS DE USO Y DIAGRAMAS DE INTERACCIÓN DEL SISTEMA

**Código:** ME-004
**Versión:** 0.2.0
**Fecha:** 10 de noviembre de 2026
**Estado:** Aprobado
**Fecha de aprobación:** 10 de noviembre de 2026
**Documento relacionado:** ME-001 — Anteproyecto de software
**Documento relacionado:** ME-002 — Diseño general y diagramas
**Documento relacionado:** ME-003 — Especificación de requisitos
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

Este documento describe las interacciones entre los usuarios y MathEngine mediante casos de uso y diagramas de flujo.

Su finalidad es representar las operaciones que podrá realizar cada usuario y establecer el comportamiento esperado del sistema ante las diferentes solicitudes.

Permitirá:

- Identificar las funciones principales.
- Describir las secuencias de interacción.
- Definir las respuestas esperadas.
- Identificar situaciones excepcionales.
- Relacionar los casos de uso con los requisitos.
- Facilitar el diseño de las interfaces y los componentes técnicos.

# 2. ACTORES DEL SISTEMA

Se consideran los siguientes actores:

| Código | Actor | Responsabilidad | Etapa |
|---|---|---|---|
| ACT-01 | Usuario | Utiliza las funciones generales de MathEngine. | Etapa 1 |
| ACT-02 | Estudiante | Consulta, resuelve y experimenta con ejercicios. | Etapa 1 |
| ACT-03 | Docente | Utiliza problemas y contenidos matemáticos con fines educativos. | Etapa 2+ |
| ACT-04 | Administrador | Gestiona los contenidos y las configuraciones autorizadas. | Etapa 2+ |
| ACT-05 | Motor matemático | Procesa expresiones y ejecuta cálculos. | Etapa 1 |
| ACT-06 | Motor de visualización | Genera representaciones gráficas. | Etapa 1 |
| ACT-07 | Motor OCR | Reconoce expresiones matemáticas contenidas en imágenes. | Etapa 1 |

Los actores ACT-05, ACT-06 y ACT-07 representan componentes internos, no personas que ingresan directamente a la plataforma.

**Nota:** la diferenciación de cuentas y permisos para Docente y Administrador se evaluará en el diseño detallado y se implementará en etapas posteriores a la Etapa 1, conforme a lo establecido en ME-003 (aspectos pendientes de definición).

# 3. CATÁLOGO GENERAL DE CASOS DE USO

Se establecen inicialmente los siguientes casos de uso:

| Código | Caso de uso | Actor principal | Etapa |
|---|---|---|---|
| CU-001 | Ingresar ejercicio matemático | Usuario | Etapa 1 |
| CU-002 | Resolver ejercicio | Usuario | Etapa 1 |
| CU-003 | Consultar procedimiento paso a paso | Usuario | Etapa 1 |
| CU-004 | Verificar resultado | Usuario | Etapa 1 |
| CU-005 | Visualizar una función o resultado | Usuario | Etapa 1 |
| CU-006 | Resolver ejercicio desde una imagen | Usuario | Etapa 1 |
| CU-007 | Consultar biblioteca de problemas | Usuario | Etapa 2+ |
| CU-008 | Consultar problema aplicado a ingeniería | Estudiante | Etapa 2+ |
| CU-009 | Experimentar con un modelo matemático | Estudiante | Etapa 2+ |
| CU-010 | Comparar escenarios de simulación | Estudiante | Etapa 2+ |
| CU-011 | Consultar historial | Usuario | Etapa 1 |
| CU-012 | Exportar resultados | Usuario | Etapa 1 |
| CU-013 | Gestionar contenidos de la biblioteca | Administrador | Etapa 2+ |
| CU-014 | Gestionar configuraciones del sistema | Administrador | Etapa 2+ |

# 4. DESCRIPCIÓN DETALLADA DE LOS CASOS DE USO

## CU-001 — Ingresar ejercicio matemático

**Objetivo:** Permitir que el usuario introduzca una expresión o problema matemático.

**Actor principal:** Usuario.

**Precondiciones:**
- MathEngine debe estar disponible.
- El usuario debe acceder a la interfaz principal.

**Flujo principal:**
1. El usuario selecciona la opción de ingresar ejercicio.
2. El sistema presenta un área de entrada matemática.
3. El usuario escribe una expresión o problema.
4. El sistema interpreta la entrada.
5. El sistema valida su estructura.
6. El sistema presenta una vista previa.
7. El usuario confirma que la entrada es correcta.

**Flujos alternativos:**
- Si la expresión es inválida, el sistema muestra el error.
- Si faltan datos, solicita completar la información.
- Si la notación no es compatible, comunica la limitación.

**Resultado esperado:** El ejercicio queda preparado para su resolución.

**Requisitos relacionados:** RF-001, RF-002, RF-003.

## CU-002 — Resolver ejercicio

**Objetivo:** Ejecutar la resolución matemática de un problema.

**Actor principal:** Usuario.

**Actores secundarios:** Motor matemático.

**Precondiciones:**
- Existe un ejercicio válido.
- El módulo matemático correspondiente está implementado.

**Flujo principal:**
1. El usuario solicita resolver el ejercicio.
2. El sistema identifica el tipo de operación.
3. Determina el módulo matemático correspondiente.
4. Prepara los datos para el motor matemático.
5. Ejecuta el procedimiento.
6. Recibe los resultados.
7. Comprueba su validez cuando sea posible.
8. Presenta el resultado.

**Flujos alternativos:**
- Si no existe un método implementado, informa la limitación.
- Si no se encuentra solución, presenta la condición correspondiente.
- Si el cálculo requiere demasiados recursos, controla su ejecución.
- Si se produce un error numérico, informa la situación.

**Resultado esperado:** El usuario recibe el resultado matemático y su estado de verificación.

**Requisitos relacionados:** RF-005 a RF-011.

## CU-003 — Consultar procedimiento paso a paso

**Objetivo:** Mostrar cómo se obtiene una solución matemática.

**Actor principal:** Usuario.

**Precondiciones:**
- Existe un ejercicio resuelto.
- Se dispone de un procedimiento explicativo para ese tipo de problema.

**Flujo principal:**
1. El usuario selecciona la opción de procedimiento.
2. El sistema identifica el método utilizado.
3. Presenta las fórmulas aplicadas.
4. Explica las transformaciones realizadas.
5. Presenta las operaciones intermedias.
6. Muestra el resultado final.
7. Explica el significado de la solución.

**Flujos alternativos:**
- Si no existe una explicación paso a paso disponible, el sistema lo comunica.
- Si existen varios métodos implementados, puede presentar alternativas.

**Resultado esperado:** El usuario comprende el procedimiento seguido.

**Requisitos relacionados:** RF-012, RF-013, RF-014, RF-017.

## CU-004 — Verificar resultado

**Objetivo:** Comprobar que una solución cumple las condiciones del problema.

**Actor principal:** Usuario.

**Precondiciones:**
- Existe un resultado matemático.

**Flujo principal:**
1. El usuario solicita verificar el resultado.
2. El sistema identifica el tipo de problema.
3. Selecciona un método de comprobación compatible.
4. Ejecuta la verificación.
5. Compara los resultados.
6. Presenta el estado de la comprobación.

**Flujos alternativos:**
- Si no existe un método de verificación aplicable, el sistema lo indica.
- Si se detecta una discrepancia, presenta la información disponible.

**Resultado esperado:** Se informa si el resultado ha sido verificado, no verificado o presenta inconsistencias.

**Requisitos relacionados:** RF-016, RNF-014, RNF-016.

## CU-005 — Visualizar una función o resultado

**Objetivo:** Representar gráficamente una expresión o modelo matemático.

**Actor principal:** Usuario.

**Actor secundario:** Motor de visualización.

**Flujo principal:**
1. El usuario selecciona la opción de graficar.
2. El sistema identifica la función o modelo.
3. Solicita los parámetros necesarios.
4. El usuario define los rangos de representación.
5. El sistema genera la gráfica.
6. Presenta la visualización.
7. Permite modificar los parámetros disponibles.

**Flujos alternativos:**
- Si la función no puede representarse, se informa la causa.
- Si faltan parámetros, se solicitan.
- Si se superan los límites de procesamiento, se controla la operación.

**Resultado esperado:** El usuario obtiene una representación visual del comportamiento matemático.

**Requisitos relacionados:** RF-018 a RF-021.

## CU-006 — Resolver ejercicio desde una imagen

**Objetivo:** Obtener una expresión matemática procesable a partir de una fotografía o imagen.

**Actor principal:** Usuario.

**Actor secundario:** Motor OCR.

**Flujo principal:**
1. El usuario selecciona la opción de reconocimiento.
2. Carga una imagen.
3. El sistema procesa el archivo.
4. El motor OCR reconoce el contenido.
5. El sistema convierte el reconocimiento a una representación matemática.
6. Presenta el contenido identificado.
7. El usuario revisa y corrige los posibles errores.
8. Confirma la expresión.
9. El sistema permite continuar con la resolución.

**Flujos alternativos:**
- Si la imagen tiene poca calidad, solicita otra imagen.
- Si existen símbolos no reconocidos, los identifica.
- Si el reconocimiento es incompleto, permite corregir manualmente.

**Resultado esperado:** Se obtiene un ejercicio matemático validado por el usuario.

**Requisitos relacionados:** RF-004, RF-001, RF-003.

## CU-007 — Consultar biblioteca de problemas

**Objetivo:** Facilitar la búsqueda de ejercicios organizados por contenido matemático.

**Actor principal:** Usuario.

**Flujo principal:**
1. El usuario ingresa a la biblioteca.
2. Selecciona un módulo matemático.
3. Selecciona un tema o subtema.
4. Puede aplicar filtros por dificultad y categoría.
5. El sistema presenta los problemas disponibles.
6. El usuario selecciona un problema.
7. El sistema presenta el enunciado y la solución estructurada.

**Flujos alternativos:**
- Si no existen problemas para el filtro seleccionado, informa que no hay resultados.
- Si el usuario cambia los filtros, actualiza la consulta.

**Resultado esperado:** El usuario encuentra y consulta un problema de su interés.

**Requisitos relacionados:** RF-022 a RF-027.

## CU-008 — Consultar problema aplicado a ingeniería

**Objetivo:** Estudiar cómo se utilizan las matemáticas para representar y resolver un fenómeno de ingeniería.

**Actor principal:** Estudiante.

**Flujo principal:**
1. El estudiante selecciona un área de ingeniería.
2. El sistema presenta problemas disponibles.
3. El estudiante selecciona un problema.
4. El sistema presenta la situación o fenómeno.
5. Muestra los datos y las condiciones.
6. Explica el modelo matemático.
7. Presenta el desarrollo de la solución.
8. Explica la interpretación física o técnica.
9. Muestra la verificación y las limitaciones.

**Flujos alternativos:**
- Si el problema contiene datos experimentales, identifica su procedencia.
- Si utiliza un modelo simplificado, muestra sus hipótesis.
- Si existe una simulación asociada, permite acceder a ella.

**Resultado esperado:** El estudiante comprende la relación entre el modelo matemático y la aplicación de ingeniería.

**Requisitos relacionados:** RF-023, RF-025, RF-026, RF-027 y RCA-001 a RCA-008.

## CU-009 — Experimentar con un modelo matemático

**Objetivo:** Permitir que el usuario modifique parámetros y estudie el comportamiento de un fenómeno.

**Actor principal:** Estudiante.

**Actores secundarios:** Motor matemático y motor de visualización.

**Precondiciones:**
- Existe un modelo disponible.
- El modelo tiene parámetros definidos.
- Los rangos de modificación están establecidos.

**Flujo principal:**
1. El estudiante selecciona un modelo.
2. El sistema presenta su descripción.
3. Muestra las variables y parámetros.
4. El estudiante modifica uno o varios parámetros.
5. El sistema valida los valores.
6. Ejecuta la simulación.
7. Presenta los resultados.
8. Genera las representaciones gráficas correspondientes.
9. Explica los cambios observados.

**Flujos alternativos:**
- Si el parámetro está fuera del rango permitido, solicita corregirlo.
- Si el modelo no puede ejecutarse, informa el error.
- Si faltan condiciones iniciales, solicita completarlas.

**Resultado esperado:** El estudiante observa y comprende cómo influyen las variables en el comportamiento del modelo.

**Requisitos relacionados:** RF-028 a RF-033.

## CU-010 — Comparar escenarios de simulación

**Objetivo:** Comparar los resultados obtenidos al modificar las condiciones de un mismo modelo.

**Actor principal:** Estudiante.

**Flujo principal:**
1. El estudiante selecciona un modelo.
2. Define un primer escenario.
3. Ejecuta la simulación.
4. Define un segundo escenario modificando parámetros.
5. Ejecuta nuevamente el modelo.
6. El sistema presenta los resultados comparados.
7. Genera una representación gráfica conjunta cuando corresponda.
8. Explica las diferencias observadas.

**Resultado esperado:** El usuario puede identificar el efecto de los cambios de parámetros.

**Requisitos relacionados:** RF-031, RF-032, RF-033.

## CU-011 — Consultar historial

**Objetivo:** Recuperar operaciones realizadas anteriormente.

**Actor principal:** Usuario.

**Flujo principal:**
1. El usuario ingresa al historial.
2. El sistema presenta los registros disponibles.
3. El usuario aplica filtros.
4. Selecciona un registro.
5. El sistema muestra la información almacenada.

**Flujos alternativos:**
- Si el historial está vacío, muestra un mensaje informativo.
- Si no se puede recuperar un registro, informa el problema.

**Resultado esperado:** El usuario puede consultar operaciones anteriores.

**Requisitos relacionados:** RF-034, RF-035, RF-036.

## CU-012 — Exportar resultados

**Objetivo:** Permitir guardar o compartir resultados matemáticos.

**Actor principal:** Usuario.

**Flujo principal:**
1. El usuario selecciona un ejercicio resuelto.
2. Solicita exportar.
3. Selecciona un formato disponible.
4. El sistema prepara el documento.
5. Presenta la opción de guardar o compartir.
6. El usuario confirma la operación.

**Resultado esperado:** El usuario obtiene un archivo con el resultado y la información seleccionada.

**Requisitos relacionados:** RF-038.

## CU-013 — Gestionar contenidos de la biblioteca

**Objetivo:** Administrar los problemas y materiales disponibles.

**Actor principal:** Administrador.

**Etapa:** 2+ (no forma parte de la primera versión funcional).

**Flujo principal:**
1. El administrador accede a las funciones autorizadas.
2. Selecciona la gestión de contenidos.
3. Crea, modifica o revisa un problema.
4. Completa su clasificación.
5. Comprueba los datos y procedimientos.
6. Confirma los cambios.
7. El sistema actualiza el contenido.

**Flujos alternativos:**
- Si faltan datos obligatorios, impide confirmar.
- Si existen inconsistencias, solicita revisión.
- Si el usuario no tiene autorización, deniega la operación.

**Resultado esperado:** La biblioteca conserva contenidos organizados y revisados.

**Requisitos relacionados:** RF-022 a RF-027.

## CU-014 — Gestionar configuraciones del sistema

**Objetivo:** Administrar las configuraciones generales permitidas.

**Actor principal:** Administrador.

**Etapa:** 2+ (no forma parte de la primera versión funcional).

**Flujo principal:**
1. El administrador accede a las configuraciones.
2. El sistema comprueba los permisos.
3. Presenta las opciones disponibles.
4. El administrador modifica una configuración.
5. El sistema valida los cambios.
6. Guarda la configuración.
7. Informa el resultado.

**Resultado esperado:** Las configuraciones autorizadas quedan actualizadas.

# 5. DIAGRAMA GENERAL DE CASOS DE USO

El siguiente esquema representa las principales funciones de MathEngine.

```mermaid
flowchart TD
    U[Usuario]
    E[Estudiante]
    D[Docente]
    A[Administrador]

    U --> C1[Ingresar ejercicio]
    U --> C2[Resolver ejercicio]
    U --> C3[Consultar procedimiento]
    U --> C4[Verificar resultado]
    U --> C5[Visualizar gráficas]
    U --> C6[Reconocer ejercicio desde imagen]
    U --> C7[Consultar historial]
    U --> C8[Exportar resultados]

    E --> C9[Consultar biblioteca]
    E --> C10[Consultar problemas de ingeniería]
    E --> C11[Experimentar con modelos]
    E --> C12[Comparar simulaciones]

    D --> C9
    D --> C10

    A --> C13[Gestionar biblioteca]
    A --> C14[Gestionar configuraciones]
```

# 6. FLUJO GENERAL DE RESOLUCIÓN MATEMÁTICA

```mermaid
flowchart TD
    A([Inicio]) --> B[Ingresar problema]
    B --> C{¿Entrada válida?}

    C -->|No| D[Mostrar errores]
    D --> B

    C -->|Sí| E[Identificar tipo de problema]
    E --> F[Seleccionar módulo matemático]
    F --> G[Preparar datos]
    G --> H[Ejecutar procedimiento]
    H --> I{¿Se obtuvo solución?}

    I -->|No| J[Informar limitación o error]
    I -->|Sí| K[Verificar resultado]

    K --> L[Presentar procedimiento]
    L --> M[Mostrar resultado]
    M --> N{¿Solicita gráfica?}

    N -->|Sí| O[Generar visualización]
    N -->|No| P[Finalizar]

    O --> P
    J --> P
    P --> Q([Fin])
```

# 7. FLUJO DE PROBLEMAS APLICADOS A INGENIERÍA

```mermaid
flowchart TD
    A([Inicio]) --> B[Seleccionar área de ingeniería]
    B --> C[Seleccionar problema]
    C --> D[Presentar fenómeno]
    D --> E[Identificar variables y unidades]
    E --> F[Explicar fundamento matemático]
    F --> G[Construir modelo]
    G --> H[Resolver modelo]
    H --> I[Interpretar resultados]
    I --> J[Verificar solución]
    J --> K{¿Tiene simulación?}

    K -->|Sí| L[Modificar parámetros]
    L --> M[Ejecutar simulación]
    M --> N[Comparar resultados]
    N --> O[Explicar comportamiento]

    K -->|No| P[Presentar conclusiones]
    O --> P
    P --> Q([Fin])
```

# 8. FLUJO DEL LABORATORIO DE SIMULACIÓN

```mermaid
flowchart TD
    A([Inicio]) --> B[Seleccionar modelo]
    B --> C[Mostrar descripción y ecuaciones]
    C --> D[Mostrar variables y parámetros]
    D --> E[Modificar parámetros]
    E --> F{¿Valores válidos?}

    F -->|No| G[Informar valores incorrectos]
    G --> E

    F -->|Sí| H[Ejecutar simulación]
    H --> I[Calcular resultados]
    I --> J[Generar gráficas]
    J --> K[Interpretar cambios]
    K --> L{¿Desea otro escenario?}

    L -->|Sí| E
    L -->|No| M[Finalizar]
    M --> N([Fin])
```

# 9. RELACIÓN ENTRE CASOS DE USO Y REQUISITOS

| Caso de uso | Requisitos principales |
|---|---|
| CU-001 | RF-001 a RF-003 |
| CU-002 | RF-005 a RF-011 |
| CU-003 | RF-012 a RF-015, RF-017 |
| CU-004 | RF-016 |
| CU-005 | RF-018 a RF-021 |
| CU-006 | RF-004 |
| CU-007 | RF-022 a RF-026 |
| CU-008 | RF-023, RF-025 a RF-027, RCA-001 a RCA-008 |
| CU-009 | RF-028 a RF-031, RF-033 |
| CU-010 | RF-031 a RF-033 |
| CU-011 | RF-034 a RF-037 |
| CU-012 | RF-038 |
| CU-013 | RF-022 a RF-027 |
| CU-014 | RNF-012 y requisitos de administración por definir |

# 10. CONSIDERACIONES DE DISEÑO

Los casos de uso establecen el comportamiento esperado, pero no determinan todavía la tecnología definitiva ni el diseño visual de las interfaces.

Se deberán considerar los siguientes principios:

1. Mantener una interfaz clara y sencilla.
2. Evitar que el usuario necesite conocimientos técnicos para realizar operaciones comunes.
3. Separar la entrada de datos del procesamiento matemático.
4. Presentar los resultados de forma ordenada.
5. Permitir que el usuario comprenda los procedimientos.
6. Facilitar la experimentación con modelos.
7. Evitar ejecuciones de operaciones no autorizadas.
8. Controlar el consumo de recursos.
9. Mantener compatibilidad entre PC y dispositivos móviles.
10. Diferenciar las funciones disponibles localmente de aquellas que puedan necesitar conexión.
11. Validar las entradas antes de iniciar cualquier procesamiento matemático. Si se detectan errores, informar inmediatamente al usuario indicando qué debe corregir. Solo se ejecutará la resolución cuando los datos sean válidos. Si el problema es válido pero no tiene solución o el motor no puede resolverlo, se informará después del procesamiento.

# 11. DECISIONES PENDIENTES

Los siguientes aspectos fueron evaluados y se consideran resueltos por los documentos indicados:

| Aspecto | Estado | Documento que lo resuelve |
|---------|--------|---------------------------|
| Cuentas de usuario en la primera versión | Pendiente | Se evaluará en el diseño detallado |
| Permisos diferenciados para Docente y Administrador | Pendiente | Se evaluará en el diseño detallado (Etapa 2+) |
| Incorporación de contenido desde la interfaz administrativa | Pendiente | Se definirá junto con CU-013 (Etapa 2+) |
| Formatos de exportación disponibles inicialmente | Pendiente | Se definirán en el diseño técnico |
| Gestión de historiales | Pendiente | Se definirá junto con ME-T03 |
| Funciones accesibles sin conexión | **Resuelto** | ME-013 |
| Modelos de ingeniería de la primera versión | Pendiente | Se definirá en la planificación de versiones |
| Operaciones disponibles desde dispositivos móviles | **Resuelto** | ME-013 |

Los aspectos marcados como pendientes se resolverán en las etapas correspondientes y se registrarán en `CHANGELOG.md` cuando se cierren.

# 12. CONTROL DE VERSIONES

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 0.1.0 | 10/11/2026 | Primera propuesta de casos de uso y diagramas de interacción. |
| 0.2.0 | 10/11/2026 | Corrección del typo en la sección 10 (punto 11); incorporación de la columna "Etapa" en el catálogo de actores y de casos de uso; nota sobre Docente y Administrador como funcionalidad de Etapa 2+; actualización de la sección 11 con el estado de cada decisión pendiente; ampliación de referencias cruzadas en el encabezado; unificación del estado del documento a Aprobado. |

# 13. ESTADO DEL DOCUMENTO

**Estado actual:** Aprobado.

Este documento ha sido revisado y aprobado por BoxStone y constituye la referencia oficial de casos de uso y diagramas de interacción de MathEngine.

Las modificaciones posteriores deberán registrarse en el control de versiones y en `CHANGELOG.md`.

---

**BOXSTONE**
Titular y responsable del proyecto MathEngine.

© 2026 BoxStone. Todos los derechos reservados.