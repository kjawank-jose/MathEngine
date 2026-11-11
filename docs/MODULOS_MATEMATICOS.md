# BOXSTONE

# CATÁLOGO DE MÓDULOS MATEMÁTICOS Y CIENTÍFICOS

**Proyecto:** MathEngine — Plataforma de resolución matemática y científica para ingeniería  
**Código:** ME-006  
**Versión:** 0.2.0  
**Fecha:** 10 de noviembre de 2026  
**Estado:** Aprobado  
**Documento relacionado:** ME-001 — Anteproyecto  
**Titular:** BoxStone  
**Identificador técnico:** kjwank

© 2026 BoxStone. Todos los derechos reservados.

---

## 1. Propósito del documento

Este documento define el catálogo funcional de los módulos matemáticos y científicos que conformarán MathEngine.

Su objetivo es establecer qué tipos de problemas podrá resolver la plataforma, qué operaciones estarán disponibles y cómo deberán presentarse los resultados.

Este catálogo servirá como referencia para:

- Diseñar la arquitectura de los motores de cálculo.
- Definir los requerimientos funcionales de cada módulo.
- Establecer las prioridades de desarrollo.
- Preparar las pruebas matemáticas y científicas.
- Identificar las limitaciones de cada motor.
- Facilitar la incorporación de nuevas disciplinas.

La inclusión de un tema en este catálogo no significa que ya esté implementado. Cada módulo deberá pasar por diseño, especificación, desarrollo, pruebas y validación.

## 2. Clasificación de prioridades

| Prioridad | Descripción                                        |
| --------- | -------------------------------------------------- |
| P0        | Fundamentos matemáticos y herramientas esenciales. |
| P1        | Matemática avanzada y aplicaciones de ingeniería.  |
| P2        | Especialidades científicas y ampliaciones futuras. |

Las prioridades representan una propuesta de planificación, no una fecha de entrega ni una garantía de implementación.

## 3. Capacidades comunes de los motores

Los motores deberán ofrecer, cuando corresponda, las siguientes capacidades:

1. **Cálculo simbólico:** manipulación algebraica y obtención de expresiones exactas.
2. **Cálculo numérico:** aproximaciones mediante métodos computacionales.
3. **Resolución paso a paso:** explicación del procedimiento matemático utilizado.
4. **Verificación:** sustitución, comprobación, estimación del error o comparación con métodos alternativos.
5. **Representación gráfica:** visualización de funciones, curvas, superficies y campos.
6. **Unidades físicas:** interpretación y conversión de unidades cuando corresponda.
7. **Condiciones y restricciones:** dominio, continuidad, intervalos, hipótesis y condiciones iniciales.
8. **Precisión configurable:** control de cifras significativas y precisión numérica.
9. **Clasificación del resultado:** solución exacta, aproximada, general, particular, única, múltiple o inexistente, según corresponda.
10. **Explicación de limitaciones:** informar cuando un resultado no pueda verificarse o cuando el método tenga restricciones.

No todos los motores podrán ofrecer todas estas capacidades desde su primera versión.

## 4. Catálogo de módulos

### ME-M01 — Álgebra y fundamentos matemáticos

**Prioridad: P0**

Operaciones previstas:

- Operaciones con números reales y complejos.
- Fracciones, potencias, radicales y logaritmos.
- Simplificación de expresiones algebraicas.
- Productos notables y factorización.
- Expansión y reducción de polinomios.
- Resolución de ecuaciones e inecuaciones.
- Sistemas de ecuaciones algebraicas.
- Desigualdades y valor absoluto.
- Manipulación de expresiones racionales.
- Resolución de ecuaciones polinómicas.
- Identidades y equivalencias algebraicas.

### ME-M02 — Cálculo diferencial

**Prioridad: P0**

Operaciones previstas:

- Límites finitos e infinitos.
- Límites laterales.
- Continuidad y discontinuidades.
- Derivadas de funciones elementales.
- Reglas de derivación.
- Derivación implícita y logarítmica.
- Derivadas de orden superior.
- Regla de L'Hôpital.
- Rectas tangentes y normales.
- Máximos y mínimos locales y absolutos.
- Puntos críticos.
- Crecimiento y decrecimiento.
- Concavidad e inflexión.
- Problemas de optimización.
- Aplicaciones de tasas relacionadas.

### ME-M03 — Cálculo integral

**Prioridad: P0**

Operaciones previstas:

- Integrales indefinidas.
- Integrales definidas.
- Integración por sustitución.
- Integración por partes.
- Integración de funciones racionales.
- Integración trigonométrica.
- Sustitución trigonométrica.
- Integrales impropias.
- Integrales numéricas.
- Áreas entre curvas.
- Volúmenes de revolución.
- Longitud de arco.
- Áreas de superficies.
- Aplicaciones físicas del cálculo integral.

### ME-M04 — Cálculo multivariable y vectorial

**Prioridad: P1**

Operaciones previstas:

- Funciones de varias variables.
- Límites y continuidad multivariable.
- Derivadas parciales.
- Gradiente y derivadas direccionales.
- Plano tangente.
- Matriz hessiana.
- Regla de la cadena multivariable.
- Máximos y mínimos de varias variables.
- Multiplicadores de Lagrange.
- Integrales dobles y triples.
- Integrales de línea y superficie.
- Campos escalares y vectoriales.
- Divergencia y rotacional.
- Teoremas de Green, Gauss y Stokes.
- Coordenadas polares, cilíndricas y esféricas.

### ME-M05 — Ecuaciones diferenciales

**Prioridad: P1**

Operaciones previstas:

- Ecuaciones diferenciales ordinarias de primer orden.
- Variables separables.
- Ecuaciones lineales.
- Ecuaciones exactas.
- Ecuaciones homogéneas.
- Ecuaciones de orden superior.
- Ecuaciones lineales con coeficientes constantes.
- Sistemas de ecuaciones diferenciales.
- Problemas de valor inicial.
- Problemas de valores en la frontera.
- Soluciones analíticas y numéricas.
- Estudio de estabilidad.
- Aplicaciones en sistemas físicos y biológicos.

### ME-M06 — Álgebra lineal

**Prioridad: P0**

Operaciones previstas:

- Vectores y operaciones vectoriales.
- Matrices y operaciones matriciales.
- Determinantes.
- Matriz inversa y transpuesta.
- Rango y dependencia lineal.
- Sistemas de ecuaciones lineales.
- Eliminación de Gauss y Gauss-Jordan.
- Espacios vectoriales y subespacios.
- Bases y dimensión.
- Transformaciones lineales.
- Valores y vectores propios.
- Diagonalización.
- Descomposición LU.
- Descomposición QR.
- Descomposición en valores singulares (SVD).
- Aplicaciones en ingeniería y computación.

### ME-M07 — Sucesiones y series

**Prioridad: P1**

Operaciones previstas:

- Sucesiones numéricas.
- Límites de sucesiones.
- Series infinitas.
- Series geométricas y telescópicas.
- Criterios de convergencia y divergencia.
- Series alternantes.
- Convergencia absoluta y condicional.
- Series de potencias.
- Radio e intervalo de convergencia.
- Series de Taylor y Maclaurin.
- Aproximación de funciones mediante polinomios.

### ME-M08 — Transformadas matemáticas

**Prioridad: P1**

Operaciones previstas:

- Transformada de Laplace.
- Transformada inversa de Laplace.
- Propiedades y teoremas de Laplace.
- Resolución de ecuaciones diferenciales mediante Laplace.
- Transformada de Fourier.
- Transformada inversa de Fourier.
- Series de Fourier.
- Transformada discreta de Fourier (DFT).
- Transformada rápida de Fourier (FFT).
- Transformada Z.
- Convolución y correlación.
- Análisis de señales en los dominios del tiempo y frecuencia.

### ME-M09 — Métodos numéricos

**Prioridad: P1**

Operaciones previstas:

- Errores absolutos, relativos y de redondeo.
- Análisis de estabilidad y condicionamiento.
- Búsqueda de raíces por bisección.
- Método de Newton-Raphson.
- Método de la secante.
- Interpolación polinómica.
- Interpolación de Lagrange y Newton.
- Ajuste de curvas y mínimos cuadrados.
- Diferenciación numérica.
- Integración numérica.
- Métodos de Euler y Runge-Kutta.
- Resolución numérica de sistemas lineales.
- Métodos iterativos.
- Estimación y control del error.

### ME-M10 — Números complejos y análisis complejo

**Prioridad: P2**

Operaciones previstas:

- Representación cartesiana y polar.
- Operaciones con números complejos.
- Forma exponencial.
- Potencias y raíces complejas.
- Funciones complejas.
- Derivación compleja.
- Integración compleja.
- Teoremas de Cauchy.
- Series de Laurent.
- Residuos y aplicaciones.
- Transformaciones conformes.

### ME-M11 — Probabilidad y estadística

**Prioridad: P1**

Operaciones previstas:

- Estadística descriptiva.
- Media, mediana, moda y dispersión.
- Distribuciones de probabilidad.
- Probabilidad condicional.
- Teorema de Bayes.
- Variables aleatorias.
- Distribuciones discretas y continuas.
- Distribución normal, binomial y Poisson.
- Intervalos de confianza.
- Pruebas de hipótesis.
- Correlación y regresión.
- Análisis de varianza.
- Muestreo y estimación.
- Análisis estadístico de datos experimentales.

### ME-M12 — Optimización e investigación de operaciones

**Prioridad: P1**

Operaciones previstas:

- Optimización sin restricciones.
- Optimización con restricciones.
- Programación lineal.
- Método simplex.
- Programación entera.
- Programación no lineal.
- Optimización convexa.
- Problemas de transporte y asignación.
- Teoría de decisiones.
- Modelos de redes.
- Optimización multiobjetivo.
- Análisis de sensibilidad.

### ME-M13 — Matemática discreta y teoría de grafos

**Prioridad: P2**

Operaciones previstas:

- Lógica proposicional y de predicados.
- Conjuntos y relaciones.
- Funciones y combinatoria.
- Permutaciones y combinaciones.
- Recurrencias.
- Inducción matemática.
- Grafos y árboles.
- Caminos y circuitos.
- Matrices de adyacencia.
- Caminos mínimos.
- Conectividad.
- Algoritmos de grafos.

### ME-M14 — Física: mecánica

**Prioridad: P1**

Operaciones previstas:

- Cinemática.
- Movimiento rectilíneo y curvilíneo.
- Dinámica y leyes de Newton.
- Trabajo y energía.
- Conservación de energía.
- Impulso y cantidad de movimiento.
- Movimiento circular.
- Rotación y torque.
- Estática y equilibrio.
- Oscilaciones.
- Gravitación.
- Modelado de sistemas mecánicos.

### ME-M15 — Física: electricidad y magnetismo

**Prioridad: P1**

Operaciones previstas:

- Carga y campo eléctrico.
- Ley de Coulomb.
- Potencial eléctrico.
- Capacitancia.
- Corriente y resistencia.
- Leyes de Ohm y Kirchhoff.
- Circuitos de corriente continua.
- Circuitos de corriente alterna.
- Campos magnéticos.
- Inducción electromagnética.
- Fuerza electromagnética.
- Análisis de circuitos.

### ME-M16 — Física: ondas, óptica y termodinámica

**Prioridad: P2**

Operaciones previstas:

- Movimiento ondulatorio.
- Ondas mecánicas y electromagnéticas.
- Frecuencia, amplitud y longitud de onda.
- Interferencia y difracción.
- Óptica geométrica.
- Reflexión y refracción.
- Temperatura y calor.
- Leyes de la termodinámica.
- Transferencia de calor.
- Procesos termodinámicos.
- Ciclos y eficiencia energética.

### ME-M17 — Mecánica de fluidos y transferencia de calor

**Prioridad: P2**

Operaciones previstas:

- Propiedades de los fluidos.
- Presión hidrostática.
- Principios de Pascal y Arquímedes.
- Ecuación de continuidad.
- Ecuación de Bernoulli.
- Flujo laminar y turbulento.
- Número de Reynolds.
- Pérdidas de carga.
- Conducción, convección y radiación.
- Balance de energía térmica.
- Modelos de transferencia de calor.

### ME-M18 — Ingeniería eléctrica y electrónica

**Prioridad: P2**

Operaciones previstas:

- Análisis de circuitos.
- Circuitos RLC.
- Respuesta transitoria y permanente.
- Análisis fasorial.
- Potencia eléctrica.
- Semiconductores.
- Diodos y transistores.
- Amplificadores operacionales.
- Circuitos digitales básicos.
- Señales y sistemas.
- Modelado matemático de circuitos.

### ME-M19 — Vibraciones y sistemas de control

**Prioridad: P2**

Operaciones previstas:

- Sistemas de uno y varios grados de libertad.
- Vibraciones libres y forzadas.
- Amortiguamiento.
- Resonancia.
- Modelado de sistemas dinámicos.
- Funciones de transferencia.
- Diagramas de bloques.
- Estabilidad de sistemas.
- Respuesta temporal y frecuencial.
- Controladores PID.
- Análisis de sistemas de control.

### ME-M20 — Matemática aplicada a ingeniería biomédica

**Prioridad: P2**

Este módulo agrupará herramientas matemáticas aplicadas a problemas biomédicos. No sustituirá el análisis clínico ni la interpretación profesional de datos médicos.

Operaciones previstas:

- Modelos matemáticos de sistemas fisiológicos.
- Modelado de crecimiento y dinámica biológica.
- Ecuaciones diferenciales aplicadas a procesos biológicos.
- Análisis de señales biomédicas.
- Procesamiento matemático de señales ECG y EEG.
- Filtrado y reducción de ruido.
- Análisis de frecuencia y tiempo-frecuencia.
- Estadística aplicada a experimentos biomédicos.
- Modelos compartimentales.
- Modelado de farmacocinética como problema matemático.
- Análisis de imágenes médicas desde el punto de vista computacional.
- Modelos de difusión y transporte.
- Introducción al procesamiento de datos biomédicos.

### ME-M21 — Análisis de imágenes y procesamiento digital

**Prioridad: P2**

Operaciones previstas:

- Representación matricial de imágenes.
- Conversión entre espacios de color.
- Transformaciones geométricas.
- Filtros espaciales.
- Detección de bordes.
- Segmentación.
- Operaciones morfológicas.
- Histogramas y contraste.
- Transformadas para análisis de imágenes.
- Medición de regiones y características.
- Procesamiento de imágenes científicas y biomédicas.

### ME-M22 — Modelado matemático y simulación

**Prioridad: P2**

Operaciones previstas:

- Construcción de modelos a partir de variables y parámetros.
- Sistemas de ecuaciones acopladas.
- Modelos dinámicos.
- Simulación de sistemas físicos.
- Simulación de procesos biológicos.
- Análisis de escenarios.
- Sensibilidad de parámetros.
- Estimación de condiciones iniciales.
- Comparación entre modelo y datos.
- Visualización de resultados de simulación.

### ME-M23 — Geometría analítica y cálculo geométrico

**Prioridad: P1**

Operaciones previstas:

- Geometría en dos y tres dimensiones.
- Rectas y planos.
- Distancias y ángulos.
- Cónicas.
- Superficies cuádricas.
- Coordenadas y transformaciones.
- Intersecciones geométricas.
- Vectores y productos escalares y vectoriales.
- Parametrización de curvas y superficies.

### ME-M24 — Álgebra abstracta y estructuras matemáticas

**Prioridad: P2**

Operaciones previstas:

- Grupos y subgrupos.
- Anillos.
- Cuerpos.
- Homomorfismos e isomorfismos.
- Clases de equivalencia.
- Aritmética modular.
- Polinomios sobre estructuras algebraicas.
- Aplicaciones introductorias a criptografía y teoría de códigos.

## 5. Módulos transversales de la plataforma

Estos componentes no son disciplinas matemáticas independientes, pero darán soporte a los motores.

### ME-T01 — Graficación y visualización

- Gráficas cartesianas 2D.
- Superficies y curvas 3D.
- Gráficas paramétricas y polares.
- Campos vectoriales.
- Representación de datos.
- Comparación de funciones y soluciones.
- Visualización de aproximaciones y errores.
- Exportación de gráficos cuando sea viable.

### ME-T02 — Reconocimiento de expresiones matemáticas (OCR)

- Captura de imágenes.
- Carga de fotografías.
- Detección de regiones con contenido matemático.
- Reconocimiento de expresiones.
- Conversión a una representación matemática procesable.
- Vista previa del reconocimiento.
- Corrección manual antes de resolver.
- Advertencia cuando la lectura sea incierta.

El OCR será una herramienta de entrada, no una garantía de interpretación correcta. El usuario deberá poder revisar y corregir la expresión reconocida.

### ME-T03 — Historial y gestión de ejercicios

- Registro de problemas ingresados.
- Almacenamiento de resultados.
- Fecha y hora.
- Clasificación por módulo.
- Búsqueda y filtros.
- Recuperación de ejercicios.
- Eliminación de registros.
- Exportación e importación cuando sea viable.

### ME-T04 — Presentación y explicación matemática

- Renderizado de fórmulas.
- Explicación de pasos.
- Identificación del método utilizado.
- Presentación de resultados exactos y aproximados.
- Notación matemática consistente.
- Advertencias sobre restricciones y supuestos.
- Presentación de verificaciones.

## 6. Formatos de entrada y salida

### Entradas previstas

- Expresiones matemáticas escritas.
- Ecuaciones y sistemas.
- Funciones y parámetros.
- Tablas y conjuntos de datos.
- Condiciones iniciales y restricciones.
- Fotografías e imágenes con expresiones matemáticas.
- Unidades físicas.

### Salidas previstas

- Resultado matemático.
- Procedimiento y pasos de resolución.
- Método aplicado.
- Gráficos cuando corresponda.
- Unidades y dimensiones.
- Verificación del resultado.
- Advertencias y limitaciones.
- Exportación de resultados, según el módulo.

## 7. Reglas de confiabilidad matemática

1. No presentar una aproximación como si fuera una solución exacta.
2. No ocultar condiciones necesarias para la validez de una solución.
3. Informar cuando existan múltiples soluciones.
4. Informar cuando no se encuentre una solución dentro de las condiciones establecidas.
5. Diferenciar una solución simbólica de una solución numérica.
6. Indicar el método utilizado cuando sea posible.
7. Verificar los resultados mediante sustitución, cálculo alternativo o estimación del error, según corresponda.
8. No inventar pasos matemáticos para completar una explicación.
9. Si el motor no puede justificar un paso, deberá indicarlo.
10. Mantener trazabilidad entre el problema ingresado, el procedimiento y el resultado.

## 8. Estrategia de implementación

La implementación será progresiva.

**Etapa A — Fundamentos**

- Álgebra.
- Cálculo diferencial.
- Cálculo integral.
- Álgebra lineal.
- Graficación básica.
- Presentación matemática.
- Historial inicial.

**Etapa B — Ingeniería matemática**

- Ecuaciones diferenciales.
- Cálculo multivariable.
- Sucesiones y series.
- Transformadas.
- Métodos numéricos.
- Probabilidad y estadística.
- Física y análisis de circuitos.

**Etapa C — Especialización**

- Optimización.
- Mecánica de fluidos.
- Control y vibraciones.
- Procesamiento de señales.
- Modelado y simulación.
- Ingeniería biomédica.
- Procesamiento de imágenes.

**Etapa D — Ampliación científica**

- Análisis complejo.
- Matemática discreta.
- Álgebra abstracta.
- Otros módulos que se incorporen mediante control de cambios.

Las etapas son una propuesta inicial. Su orden definitivo dependerá de los requerimientos, las dependencias técnicas, la complejidad y las pruebas de viabilidad.

## 9. Criterios para aprobar cada módulo

Antes de iniciar el desarrollo de un módulo se deberá documentar:

- Objetivo y alcance.
- Operaciones incluidas.
- Entradas admitidas.
- Salidas esperadas.
- Métodos matemáticos disponibles.
- Casos límite y restricciones.
- Motor o biblioteca propuesta.
- Pruebas de referencia.
- Criterios de verificación.
- Limitaciones conocidas.

Un módulo no se considerará terminado únicamente porque produzca un resultado. También deberá superar sus pruebas y presentar correctamente sus condiciones y limitaciones.

## 10. Temas pendientes de definición

- Orden definitivo de implementación.
- Profundidad de las explicaciones paso a paso.
- Selección de motores y bibliotecas por módulo.
- Alcance inicial de OCR y reconocimiento matemático.
- Capacidad de funcionamiento sin conexión en PC y móviles.
- Formatos de exportación.
- Precisión numérica configurable.
- Catálogo de ejercicios de prueba y resultados de referencia.

## 11. Control de versiones

| Versión | Fecha      | Descripción                                                         |
| ------- | ---------- | ------------------------------------------------------------------- |
| 0.1.0   | 10/11/2026 | Creación del catálogo inicial de módulos matemáticos y científicos. |

**Estado:** Borrador sujeto a revisión y aprobación.

---

**Documento técnico de planificación — BoxStone**

© 2026 BoxStone. Todos los derechos reservados.

## 14. APROBACIÓN FORMAL

El documento ME-006, versión 0.2.0, ha sido revisado
y aprobado por el titular del proyecto BoxStone.

**Fecha de aprobación:** 10 de noviembre de 2026.

Esta versión constituye la referencia aprobada para
el desarrollo y planificación de los módulos matemáticos
y científicos de MathEngine.

© 2026 BoxStone. Todos los derechos reservados.
