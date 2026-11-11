# BOXSTONE
# DECISIONES TÉCNICAS — MathEngine

**Proyecto:** MathEngine  
**Código:** Pendiente de asignación documental  
**Titular:** BoxStone  
**Identificador técnico:** kjwank  
**Versión:** 0.1.0  
**Fecha:** 10 de noviembre de 2026  
**Estado:** Aprobado  

© 2026 BoxStone. Todos los derechos reservados.

---

## 1. Propósito del documento

Este documento registra los lineamientos y decisiones técnicas que orientarán el desarrollo de MathEngine.

Su finalidad es mantener un registro claro de:

- Decisiones técnicas establecidas.
- Tecnologías propuestas.
- Alternativas pendientes de evaluación.
- Restricciones técnicas y económicas.
- Justificación de las decisiones adoptadas.

Ninguna tecnología propuesta deberá considerarse definitivamente seleccionada hasta completar su evaluación y aprobación correspondiente.

## 2. Principios técnicos generales

Se establecen los siguientes principios:

1. Priorizar herramientas gratuitas y de código abierto.
2. Favorecer el procesamiento local.
3. Procurar el funcionamiento sin conexión a Internet.
4. Mantener compatibilidad con computadoras y dispositivos móviles.
5. Utilizar una arquitectura modular y mantenible.
6. Separar la interfaz de usuario de los motores matemáticos y científicos.
7. Validar las entradas antes de ejecutar operaciones.
8. Evitar la ejecución de código arbitrario introducido por los usuarios.
9. Diferenciar resultados exactos de aproximaciones numéricas.
10. Verificar los resultados matemáticos siempre que sea posible.
11. Documentar las dependencias y sus respectivas licencias.
12. Evitar el almacenamiento innecesario de información.

## 3. Tecnologías propuestas

Las siguientes tecnologías han sido identificadas durante el diseño del proyecto. Su incorporación definitiva dependerá de las pruebas de compatibilidad, rendimiento, licencias y funcionamiento local.

### 3.1. Backend

| Tecnología | Finalidad | Estado |
|---|---|---|
| Python | Lenguaje del backend y procesamiento científico | Propuesto |
| FastAPI | Servicios y API | Propuesto |

### 3.2. Frontend

| Tecnología | Finalidad | Estado |
|---|---|---|
| React | Interfaz de usuario | Propuesto |
| TypeScript | Desarrollo tipado | Propuesto |
| Vite | Herramienta de desarrollo y construcción | Propuesto |

Justificación de Vite: se incorpora como herramienta complementaria para facilitar el entorno de desarrollo, la ejecución local y la construcción de la aplicación frontend.

Su incorporación no sustituye ni modifica la selección propuesta de React y TypeScript.

### 3.3. Motor matemático y científico

| Tecnología | Finalidad | Estado |
|---|---|---|
| SymPy | Cálculo simbólico | Propuesto |
| NumPy | Operaciones numéricas | Propuesto |
| SciPy | Métodos científicos y matemáticos | Propuesto |
| mpmath | Cálculos de precisión arbitraria | Propuesto |
| Pint | Manejo de unidades físicas | Propuesto |

### 3.4. Representación y gráficos

| Tecnología | Finalidad | Estado |
|---|---|---|
| KaTeX | Representación de expresiones matemáticas | Propuesto |
| Plotly.js | Gráficos interactivos | Propuesto |
| Matplotlib | Generación de gráficos científicos | Propuesto |

### 3.5. Procesamiento de imágenes

| Tecnología | Finalidad | Estado |
|---|---|---|
| OpenCV | Preparación y procesamiento de imágenes | Propuesto |
| pix2tex | Reconocimiento de expresiones matemáticas | Alternativa por evaluar |
| OCR de código abierto | Reconocimiento de contenido de imágenes | Por evaluar |

### 3.6. Almacenamiento

| Tecnología | Finalidad | Estado |
|---|---|---|
| SQLite | Persistencia local inicial | Propuesto |
| PostgreSQL | Alternativa para una futura arquitectura multiusuario | Condicional |

## 4. Arquitectura y separación de responsabilidades

Se adopta como referencia la arquitectura técnica documentada en ME-007.

Se mantendrá separación entre:

- Presentación e interacción con el usuario.
- Servicios y coordinación de operaciones.
- Procesamiento matemático y científico.
- Almacenamiento y gestión de información.

Los módulos deberán comunicarse mediante interfaces y contratos definidos, evitando dependencias innecesarias entre componentes.

## 5. Decisiones sobre funcionamiento local y offline

Se establecen los siguientes lineamientos:

- Priorizar el procesamiento local de las operaciones matemáticas.
- Evitar la dependencia permanente de servicios externos.
- Procurar que las funciones principales estén disponibles sin conexión.
- Evaluar las necesidades de almacenamiento y procesamiento de cada dispositivo.
- Considerar las limitaciones de memoria y rendimiento de los teléfonos móviles.

La modalidad definitiva de ejecución en PC y dispositivos móviles todavía requiere evaluación técnica.

## 6. Seguridad y confiabilidad

MathEngine deberá cumplir los siguientes criterios:

- No ejecutar código arbitrario ingresado por los usuarios.
- Validar las expresiones mediante mecanismos controlados.
- Limitar operaciones que puedan consumir recursos excesivos.
- Gestionar errores sin interrumpir innecesariamente la aplicación.
- Diferenciar errores de entrada, errores de procesamiento y ausencia de solución.
- No presentar aproximaciones como resultados exactos.
- Separar el resultado matemático de la explicación pedagógica.
- Incorporar pruebas para verificar los resultados de cada módulo.

La validación de entradas deberá realizarse antes de iniciar el procesamiento matemático.

## 7. Política económica y de licencias

Se establece como criterio obligatorio:

- No incorporar servicios comerciales o APIs de pago sin evaluación y aprobación expresa de BoxStone.
- Priorizar bibliotecas gratuitas y de código abierto.
- Verificar las licencias de cada dependencia.
- Registrar las obligaciones de atribución, distribución y avisos legales.
- Evitar dependencias que generen costos recurrentes innecesarios.

La licencia definitiva del código propio de MathEngine permanece pendiente de decisión.

## 8. Decisiones pendientes de evaluación

Los siguientes aspectos requieren análisis técnico antes de establecer una decisión definitiva:

1. Modalidad de ejecución de MathEngine en computadoras.
2. Modalidad de instalación y funcionamiento en dispositivos móviles.
3. Viabilidad de una aplicación web progresiva (PWA).
4. Posibilidad de empaquetar una aplicación móvil nativa.
5. Compatibilidad real del procesamiento offline en cada plataforma.
6. Precisión y consumo de recursos de las herramientas OCR matemáticas.
7. Requisitos mínimos de hardware y memoria.
8. Estrategia de comunicación entre frontend y backend.
9. Organización definitiva del almacenamiento local.
10. Licencia del código propio y condiciones de distribución.

Cada evaluación deberá documentar las alternativas, ventajas, limitaciones y conclusión.

## 9. Control y aprobación de decisiones

Las decisiones técnicas importantes deberán registrarse antes de su implementación.

Cuando una decisión cambie, se deberá documentar:

- Decisión anterior.
- Nueva decisión.
- Motivo del cambio.
- Consecuencias técnicas.
- Documentos afectados.
- Versión correspondiente.

Las decisiones aprobadas no deberán modificarse sin el correspondiente registro y control de versiones.

## 10. Estado de aprobación

**Documento:** DECISIONES_TECNICAS.md  
**Versión:** 0.1.0  
**Estado:** Aprobado.

Este documento deberá ser revisado y aprobado por el titular del proyecto BoxStone antes de considerarse la referencia oficial de decisiones técnicas.

---

**BOXSTONE**  
**MathEngine — Plataforma de resolución matemática y científica para ingeniería**

© 2026 BoxStone. Todos los derechos reservados.