# BOXSTONE
# MathEngine — NORMA DE VALIDACIÓN MATEMÁTICA Y SEGURIDAD DE ENTRADA

**Código:** ME-010
**Versión:** 1.1.0
**Fecha:** 10 de noviembre de 2026
**Estado:** Aprobado
**Fecha de aprobación:** 10 de noviembre de 2026
**Documento relacionado:** ME-001 — Anteproyecto de software
**Documento relacionado:** ME-002 — Diseño general y diagramas
**Documento relacionado:** ME-003 — Especificación de requisitos
**Documento relacionado:** ME-004 — Casos de uso y diagramas de interacción
**Documento relacionado:** ME-005 — Diseño funcional y especificación detallada de módulos
**Documento relacionado:** ME-006 — Catálogo de módulos matemáticos y científicos
**Documento relacionado:** ME-007 — Arquitectura técnica detallada
**Documento relacionado:** ME-008 — Estructura del proyecto
**Documento relacionado:** ME-009 — Contrato de API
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

Definir la norma oficial de validación matemática y seguridad de entrada de MathEngine, estableciendo cómo se reciben, validan, procesan y verifican las expresiones matemáticas introducidas por el usuario, así como los límites y controles aplicables a la ejecución de los cálculos.

Este documento desarrolla los principios de seguridad y confiabilidad establecidos en ME-007 y las reglas de confiabilidad matemática de ME-006. Constituye la referencia obligatoria para la implementación de la capa de validación y de los motores matemáticos.

# 2. ALCANCE

Este documento comprende:

- El modelo de validación en capas.
- Las reglas de validación de expresiones matemáticas.
- La lista blanca de símbolos, funciones y operaciones.
- El control de recursos (tiempo, memoria, tamaño de entrada).
- La clasificación uniforme de errores.
- La verificación de resultados.
- La trazabilidad entre problema, procedimiento y resultado.
- Las prohibiciones explícitas.
- El patrón de referencia para la implementación.
- La política de licencias aplicada al código de validación.

No comprende:

- El contrato de la API (documento ME-009).
- Las convenciones de código (documento ME-012).
- La política de pruebas (documento ME-011).
- El detalle algorítmico de cada módulo matemático.
- Los términos legales completos de la licencia (documento `LICENSE`).

# 3. PRINCIPIOS DE SEGURIDAD Y VALIDACIÓN

La validación y la ejecución de cálculos deberán cumplir los siguientes principios:

1. **No ejecución de código arbitrario.** Ninguna entrada del usuario podrá ejecutarse como código Python.
2. **Validación previa.** Toda expresión deberá validarse antes de iniciar cualquier cálculo.
3. **Lista blanca.** Solo se admitirán símbolos, funciones y operaciones expresamente autorizados.
4. **Aislamiento.** La lógica de validación estará separada de la lógica matemática de cada módulo.
5. **Límites explícitos.** Todo cálculo estará sujeto a límites de tiempo, memoria y tamaño de entrada.
6. **Errores clasificados.** Los errores deberán distinguirse por tipo y presentarse de forma uniforme.
7. **Verificación.** Los resultados deberán verificarse cuando sea técnicamente posible.
8. **Trazabilidad.** Deberá conservarse la relación entre el problema ingresado, el procedimiento aplicado y el resultado obtenido.
9. **Transparencia.** Cuando un resultado no pueda verificarse o un método tenga restricciones, deberá informarse.
10. **Reproducibilidad.** Las mismas entradas deberán producir los mismos resultados en las mismas condiciones.
11. **Cumplimiento de licencias.** El código de validación debe respetar la licencia propietaria del producto y las licencias de las dependencias.

# 4. MODELO DE VALIDACIÓN EN CAPAS

Toda solicitud de cálculo deberá atravesar las siguientes capas, en este orden:

```text
Entrada del usuario
        │
        ▼
[1] Validación de formato y tamaño
        │
        ▼
[2] Parseo controlado (parse_expr con lista blanca)
        │
        ▼
[3] Verificación de símbolos, funciones y operaciones permitidas
        │
        ▼
[4] Verificación de dominio y condiciones declaradas
        │
        ▼
[5] Ejecución con límites de tiempo y memoria
        │
        ▼
[6] Verificación del resultado
        │
        ▼
[7] Clasificación y presentación del resultado
```

Si una capa falla, el procesamiento se detiene y se devuelve un error clasificado conforme a la sección 9. No se permite continuar a la capa siguiente con datos no validados.

# 5. VALIDACIÓN DE EXPRESIONES MATEMÁTICAS

## 5.1. Regla general

Toda expresión matemática introducida por el usuario deberá ser procesada mediante un analizador controlado que:

1. No utilice `eval` ni `exec`.
2. No utilice `sympify` sobre texto sin control previo.
3. Utilice `parse_expr` con un diccionario local explícito de símbolos y funciones.
4. Establezca `evaluate=False` durante el parseo para evitar simplificaciones automáticas no controladas.
5. Rechace cualquier nombre no incluido en la lista blanca.

## 5.2. Lista blanca de símbolos

Los símbolos admitidos se definirán por módulo matemático. Como base común se establecen:

- Variables de una letra: `x`, `y`, `z`, `t`, `u`, `v`, `w`, `n`, `k`, `a`, `b`, `c`, `d`, `m`.
- Constantes: `pi`, `E`, `I`, `oo` (infinito), `zoo` (infinito complejo), `nan` (no permitido como entrada; solo como resultado controlado).
- Parámetros adicionales declarados explícitamente por el usuario, cuando el módulo lo permita.

No se admitirán nombres que coincidan con funciones internas de Python, atributos especiales ni identificadores reservados.

## 5.3. Lista blanca de funciones

Las funciones admitidas se definirán por módulo. Como base común se establecen:

- Trigonométricas: `sin`, `cos`, `tan`, `cot`, `sec`, `csc`.
- Trigonométricas inversas: `asin`, `acos`, `atan`, `acot`, `asec`, `acsc`.
- Hiperbólicas: `sinh`, `cosh`, `tanh`, `coth`, `sech`, `csch`.
- Exponenciales y logarítmicas: `exp`, `log`, `ln`, `log10`.
- Potencias y raíces: `sqrt`, `cbrt`, `Abs`.
- Otras: `sign`, `floor`, `ceil`, `factorial`, `gamma`.

Toda función no incluida en la lista blanca del módulo correspondiente deberá ser rechazada.

## 5.4. Operadores admitidos

Se admitirán únicamente los operadores aritméticos y relacionales estándar:

- Aritméticos: `+`, `-`, `*`, `/`, `**`, `%`.
- Relacionales (cuando el módulo lo requiera): `==`, `<`, `<=`, `>`, `>=`.
- Agrupación: `(`, `)`.

No se admitirán operadores de asignación, acceso a atributos, indexación, llamadas a métodos ni comprensiones.

## 5.5. Rechazo de construcciones peligrosas

Deberán rechazarse explícitamente, entre otras:

- Llamadas a `__import__`, `eval`, `exec`, `open`, `compile`, `input`.
- Acceso a `__globals__`, `__builtins__`, `__class__`, `__subclasses__` o cualquier atributo con doble guion bajo.
- Importaciones, definiciones de funciones o clases.
- Cadenas de texto, listas, diccionarios o estructuras no matemáticas.
- Comentarios, saltos de línea múltiples o caracteres de control.

# 6. LISTA BLANCA DE OPERACIONES POR MÓDULO

Cada módulo matemático deberá declarar explícitamente el conjunto de operaciones que admite. Una operación no declarada se considera no permitida.

Ejemplo de estructura por módulo:

| Módulo | Operaciones admitidas (ejemplo) | Funciones adicionales admitidas |
|--------|----------------------------------|----------------------------------|
| ME-M01 Álgebra | simplificación, factorización, expansión, resolución | `sqrt`, `Abs`, `factorial` |
| ME-M02 Cálculo diferencial | derivada, límite, análisis de monotonía | lista base |
| ME-M03 Cálculo integral | integral indefinida, integral definida | lista base |
| ME-M06 Álgebra lineal | operaciones matriciales, determinante, inversa | sin funciones trascendentes |

La declaración completa de operaciones por módulo deberá registrarse en el diseño detallado de cada módulo, conforme a ME-006 y ME-011.

# 7. CONTROL DE RECURSOS

## 7.1. Límite de tiempo

Toda ejecución de cálculo deberá ejecutarse con un límite de tiempo configurable.

El mecanismo adoptado es `concurrent.futures`, por su compatibilidad multiplataforma, en particular en Windows.

Reglas:

1. El cálculo se ejecutará en un proceso o hilo separado con tiempo máximo.
2. Si se supera el límite, el cálculo se cancelará y se devolverá un error clasificado como *tiempo de ejecución excedido*.
3. El límite por defecto se definirá por módulo. Como referencia inicial: 10 segundos para operaciones elementales, 30 segundos para operaciones simbólicas complejas.
4. El usuario no podrá establecer un límite superior al máximo configurado por el sistema.

## 7.2. Límite de memoria

Se establecerá un límite de memoria por cálculo cuando el entorno lo permita. Si no es posible imponerlo a nivel de proceso, se aplicarán límites indirectos:

1. Tamaño máximo de la expresión de entrada.
2. Número máximo de términos o nodos del árbol de expresión.
3. Número máximo de variables o parámetros.
4. Profundidad máxima de anidamiento.

## 7.3. Límite de tamaño de entrada

Se establecerán límites explícitos:

- Longitud máxima de la expresión en caracteres.
- Número máximo de símbolos distintos.
- Número máximo de funciones anidadas.
- Número máximo de operadores.

Los valores concretos se definirán durante la implementación y se documentarán en ME-011.

# 8. VERIFICACIÓN DE RESULTADOS

Siempre que sea técnicamente posible, el resultado deberá verificarse antes de presentarse. Los métodos de verificación admitidos son:

1. **Sustitución.** Reemplazar la solución en la expresión original y comprobar la igualdad.
2. **Derivación.** Para integrales, derivar el resultado y comprobar que se obtiene el integrando.
3. **Cálculo alternativo.** Resolver por un método distinto y comparar.
4. **Verificación numérica.** Evaluar en puntos de prueba y comparar con el resultado simbólico.
5. **Estimación del error.** Para resultados numéricos, comparar con una cota o con un método de mayor precisión.

Reglas:

1. Si la verificación es posible y falla, el resultado no deberá presentarse como válido.
2. Si la verificación no es posible, deberá indicarse mediante una advertencia.
3. La verificación no sustituye la clasificación del resultado (exacto, aproximado, general, particular, etc.).

# 9. CLASIFICACIÓN DE ERRORES

Los errores deberán clasificarse de forma uniforme. Como mínimo:

| Código | Tipo | Descripción | Acción |
|--------|------|-------------|--------|
| E-ENT-01 | Entrada vacía | No se recibió expresión | Rechazar |
| E-ENT-02 | Entrada demasiado larga | Supera el límite de tamaño | Rechazar |
| E-ENT-03 | Caracteres no permitidos | Contiene símbolos fuera de la lista blanca | Rechazar |
| E-ENT-04 | Sintaxis inválida | La expresión no se puede analizar | Rechazar |
| E-ENT-05 | Función no permitida | Usa una función fuera de la lista del módulo | Rechazar |
| E-ENT-06 | Símbolo no permitido | Usa una variable no declarada | Rechazar |
| E-DOM-01 | Dominio inválido | La expresión requiere condiciones no declaradas | Informar |
| E-CAL-01 | Tiempo excedido | El cálculo superó el límite | Cancelar |
| E-CAL-02 | Memoria excedida | El cálculo superó el límite | Cancelar |
| E-CAL-03 | Sin solución | No se encontró solución en las condiciones dadas | Informar |
| E-CAL-04 | Resultado no verificable | No fue posible verificar el resultado | Informar con advertencia |
| E-CAL-05 | Error interno | Falla no prevista del motor | Registrar y devolver error genérico |
| E-SIS-01 | Módulo no disponible | El módulo solicitado no está implementado | Informar |

Reglas:

1. Los errores de entrada no deberán llegar al motor matemático.
2. Los errores internos no deberán exponer detalles técnicos al usuario final.
3. Cada error deberá registrarse con un identificador para facilitar su diagnóstico.

# 10. TRAZABILIDAD

Toda operación deberá conservar la siguiente información:

1. Expresión original introducida por el usuario.
2. Expresión normalizada tras el parseo.
3. Módulo y operación invocados.
4. Método aplicado.
5. Resultado obtenido.
6. Verificación realizada, si corresponde.
7. Advertencias emitidas.
8. Clasificación del resultado.

Esta información deberá poder asociarse a un registro de historial, conforme a ME-T03, y permitirá reproducir el cálculo si es necesario.

# 11. PROHIBICIONES EXPLÍCITAS

Queda prohibido:

1. Ejecutar cualquier entrada del usuario como código.
2. Usar `eval`, `exec` o `sympify` sin control previo sobre texto del usuario.
3. Permitir el acceso a atributos, módulos o funciones internas de Python.
4. Presentar una aproximación como solución exacta.
5. Ocultar condiciones necesarias para la validez de un resultado.
6. Inventar pasos matemáticos para completar una explicación.
7. Devolver un resultado sin clasificarlo cuando corresponda.
8. Ejecutar operaciones fuera de la lista blanca del módulo.
9. Exponer mensajes internos de error al usuario final.
10. Almacenar entradas del usuario sin la debida separación y control.
11. Incorporar código de terceros sin respetar su licencia original.
12. Incorporar dependencias con licencia GPL, AGPL u otra licencia copyleft que obligue a liberar el código fuente del proyecto.

# 12. POLÍTICA DE LICENCIAS APLICADA AL CÓDIGO DE VALIDACIÓN

## 12.1. Cabecera de copyright

Todo archivo fuente de la capa de validación (por ejemplo, `safe_parser.py`, `limits.py`, `errors.py`, `math_service.py`) deberá incluir la cabecera de copyright establecida en `docs/CONVENCIONES_CODIGO.md` (ME-012), sección 11:

```python
# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.
```

## 12.2. Código de terceros

1. No se incorporará código de terceros en la capa de validación sin conservar su cabecera de copyright original.
2. No se atribuirá a BoxStone la titularidad de código de terceros.
3. Todo código de terceros incorporado deberá estar registrado en `THIRD_PARTY_NOTICES.md`.

## 12.3. Dependencias de la capa de validación

Las dependencias utilizadas por la capa de validación deberán cumplir lo siguiente:

1. Tener licencia permisiva (MIT, BSD, Apache 2.0, PSF o dominio público).
2. Estar registradas en `THIRD_PARTY_NOTICES.md`.
3. No incorporar dependencias con licencia GPL, AGPL u otra licencia copyleft.

## 12.4. Prohibición de exponer el código

1. El código fuente de la capa de validación no se distribuye.
2. El binario o paquete distribuido debe incluir `LICENSE` y `THIRD_PARTY_NOTICES.md`, conforme a ME-013 sección 6.3.
3. No se permite la extracción del código de validación mediante ingeniería inversa, conforme a `LICENSE` sección 4.3.

# 13. PATRÓN DE REFERENCIA

El siguiente patrón describe, de forma conceptual, la secuencia de validación esperada. No constituye la implementación final; la implementación concreta se desarrollará conforme a ME-012 y se revisará antes de su incorporación.

```text
función validar_y_calcular(expresion, modulo, operacion):
    1. verificar_longitud(expresion)
    2. verificar_caracteres_permitidos(expresion)
    3. arbol = parse_expr(
           expresion,
           local_dict = simbolos_y_funciones_del_modulo(modulo),
           evaluate = False
       )
    4. verificar_lista_blanca(arbol, modulo)
    5. verificar_dominio(arbol, operacion)
    6. resultado = ejecutar_con_limites(
           funcion = motor[modulo][operacion],
           argumentos = arbol,
           tiempo_maximo = limite_de_tiempo(modulo),
           limite_de_memoria = limite_de_memoria(modulo)
       )
    7. verificacion = verificar_resultado(resultado, arbol, operacion)
    8. devolver clasificar(resultado, verificacion)
```

Cada paso deberá corresponder a un componente identificable de la capa de validación descrita en la sección 4.

# 14. RIESGOS IDENTIFICADOS

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Expresión maliciosa intentando ejecutar código | Alto | Lista blanca estricta, parseo controlado, prohibición de `eval`/`exec` |
| Expresión válida que consume recursos excesivos | Medio | Límites de tiempo y memoria, tamaño máximo de entrada |
| Resultado incorrecto presentado como válido | Alto | Verificación cuando sea posible; advertencia cuando no lo sea |
| Función legítima excluida por error de la lista blanca | Bajo | Revisión de la lista por módulo y pruebas de referencia |
| Error interno expuesto al usuario | Medio | Clasificación de errores y mensajes uniformes |
| Pérdida de trazabilidad | Medio | Registro estructurado de la operación completa |
| Incorporación de dependencias GPL/AGPL por error | Alto | Procedimiento de verificación en la sección 12.3 y registro en `THIRD_PARTY_NOTICES.md` |
| Falta de cabecera de copyright en archivos nuevos | Medio | Revisión previa a integración (ME-012, sección 14) |

# 15. DECISIONES PENDIENTES

1. Definición de los límites concretos de tiempo, memoria y tamaño por módulo.
2. Definición de la lista blanca específica de cada módulo.
3. Definición de los mensajes de error orientados al usuario.
4. Integración de esta norma con el contrato de API (ME-009). **Resuelto.**
5. Integración con la política de pruebas (ME-011). **Resuelto.**
6. Definición del formato de registro de trazabilidad.

# 16. CONTROL DE VERSIONES

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 0.1.0 | 10/11/2026 | Creación de la norma de validación matemática y seguridad de entrada. |
| 1.0.0 | 10/11/2026 | Aprobación formal de la norma. |
| 1.1.0 | 10/11/2026 | Incorporación de la sección 12 (política de licencias aplicada al código de validación); ampliación de la sección 11 con las prohibiciones sobre licencias; actualización de los riesgos identificados (sección 14) con los riesgos de licencias; actualización de las decisiones pendientes (sección 15); ampliación de referencias cruzadas en el encabezado. |

# 17. ESTADO DEL DOCUMENTO

**Estado actual:** Aprobado.

Este documento ha sido revisado y aprobado por BoxStone y constituye la referencia oficial de validación matemática y seguridad de entrada de MathEngine.

Las modificaciones posteriores deberán registrarse en el control de versiones y en `CHANGELOG.md`.

---

**BOXSTONE**
Titular y responsable del proyecto MathEngine.

© 2026 BoxStone. Todos los derechos reservados.