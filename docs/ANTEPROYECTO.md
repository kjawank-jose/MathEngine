# BOXSTONE
# ANTEPROYECTO DE SOFTWARE
## MathEngine — Plataforma de resolución matemática y científica para ingeniería

**Código del proyecto:** ME-001
**Versión:** 1.3.0
**Fecha:** 10 de noviembre de 2026
**Estado:** Aprobado
**Fecha de aprobación:** 10 de noviembre de 2026
**Tipo:** Aplicación multiplataforma
**Titular del proyecto:** BoxStone
**Identificador técnico:** kjwank

**Documento relacionado:** ME-002 — Diseño general y diagramas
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
**Documento relacionado:** LICENSE — Licencia de software propietario
**Documento relacionado:** THIRD_PARTY_NOTICES.md — Avisos de terceros

© 2026 BoxStone. Todos los derechos reservados.

---

# 1. DESCRIPCIÓN GENERAL

MathEngine será una plataforma de cálculo matemático, análisis científico y resolución de problemas de ingeniería. Su finalidad será proporcionar herramientas para resolver ejercicios de matemáticas avanzadas, física y disciplinas relacionadas con las ciencias aplicadas.

La aplicación permitirá introducir expresiones matemáticas manualmente, utilizar un editor de fórmulas y capturar ejercicios mediante la cámara de un dispositivo móvil o cargar imágenes desde una computadora.

El sistema interpretará los problemas, identificará el área matemática correspondiente y proporcionará procedimientos de resolución, resultados, representaciones gráficas y explicaciones comprensibles.

MathEngine estará diseñado para funcionar en computadoras y dispositivos móviles, priorizando tecnologías gratuitas, de código abierto y procesamiento local.

# 2. PLANTEAMIENTO DEL PROBLEMA

Los estudiantes de ingeniería se enfrentan frecuentemente a problemas matemáticos y científicos que requieren conocimientos avanzados, entre ellos:

- Cálculo diferencial e integral.
- Ecuaciones diferenciales.
- Transformadas de Laplace y Fourier.
- Álgebra lineal.
- Métodos numéricos.
- Física general y aplicada.
- Análisis de funciones y representaciones gráficas.

Las herramientas disponibles pueden presentar limitaciones relacionadas con costos, conectividad, restricciones de uso, explicaciones insuficientes o falta de integración entre diferentes disciplinas.

Por ello, se plantea desarrollar una plataforma que integre estas capacidades en un solo entorno de trabajo.

# 3. JUSTIFICACIÓN

MathEngine busca proporcionar una herramienta académica que permita:

1. Resolver problemas matemáticos complejos.
2. Comprender los procedimientos utilizados.
3. Verificar resultados mediante métodos alternativos.
4. Representar gráficamente funciones y soluciones.
5. Digitalizar ejercicios a partir de fotografías.
6. Consultar procedimientos y resultados anteriores.
7. Utilizar las funciones principales sin depender permanentemente de Internet.

La plataforma tendrá un enfoque educativo: no se limitará a entregar respuestas, sino que procurará explicar cómo se obtienen.

# 4. OBJETIVOS

## 4.1. Objetivo general

Diseñar y desarrollar una aplicación multiplataforma de cálculo matemático y científico, orientada principalmente a estudiantes y profesionales de ingeniería, que integre motores de cálculo simbólico y numérico, representación gráfica, interpretación de imágenes y explicación de procedimientos.

## 4.2. Objetivos específicos

- Implementar módulos especializados para diferentes áreas matemáticas.
- Integrar bibliotecas científicas de Python.
- Desarrollar una interfaz moderna, adaptable a computadoras y dispositivos móviles.
- Incorporar un sistema de reconocimiento de expresiones matemáticas mediante imágenes.
- Presentar procedimientos de resolución y resultados verificables.
- Permitir el almacenamiento y consulta del historial.
- Mantener una arquitectura modular, segura y escalable.
- Priorizar el funcionamiento local y el uso de tecnologías gratuitas.

# 5. ALCANCE FUNCIONAL

El alcance funcional de MathEngine se organiza en los módulos matemáticos y científicos definidos en el catálogo oficial **ME-006 — Catálogo de módulos matemáticos y científicos**.

ME-006 es la referencia vigente para:

- La identificación de cada módulo (ME-M01 a ME-M24).
- Las operaciones previstas por módulo.
- La clasificación de prioridades (P0, P1, P2).
- Los módulos transversales de la plataforma (ME-T01 a ME-T06).
- La estrategia de implementación por etapas (A, B, C, D).

Este anteproyecto no duplica el contenido de ME-006. Cualquier consulta sobre los módulos disponibles o sus operaciones deberá remitirse a dicho documento.

La inclusión de un módulo en ME-006 no implica su implementación inmediata. Cada módulo deberá pasar por diseño, especificación, desarrollo, pruebas y validación conforme a ME-011.

# 6. REQUISITOS FUNCIONALES

La visión inicial de requisitos funcionales se encuentra desarrollada en la sección correspondiente del anteproyecto original.

La especificación vigente y oficial de requisitos funcionales es **ME-003 — Especificación de requisitos funcionales y no funcionales**, que define 38 requisitos funcionales (RF-001 a RF-038), sus criterios de aceptación y su trazabilidad.

Cualquier discrepancia entre este anteproyecto y ME-003 deberá resolverse a favor de ME-003.

# 7. REQUISITOS NO FUNCIONALES

La visión inicial de requisitos no funcionales se encuentra desarrollada en la sección correspondiente del anteproyecto original.

La especificación vigente y oficial de requisitos no funcionales es **ME-003 — Especificación de requisitos funcionales y no funcionales**, que define 29 requisitos no funcionales (RNF-001 a RNF-029), 8 requisitos de calidad de problemas aplicados (RCA-001 a RCA-008) y los criterios generales de aceptación.

Cualquier discrepancia entre este anteproyecto y ME-003 deberá resolverse a favor de ME-003.

# 8. TECNOLOGÍAS PROPUESTAS

La selección definitiva de tecnologías se establece en **ME-007 — Arquitectura técnica detallada** y en **ME-012 — Convenciones de código y estilo**.

A modo de resumen, el stack adoptado es el siguiente:

## 8.1. Backend y motor matemático

- Python.
- FastAPI.
- SymPy: cálculo simbólico.
- NumPy: operaciones numéricas.
- SciPy: métodos científicos y matemáticos.
- mpmath: cálculos de precisión arbitraria.
- Pint: unidades físicas.
- Matplotlib: generación de gráficos.

## 8.2. Frontend

- React.
- TypeScript.
- Vite.
- KaTeX: representación de expresiones matemáticas.
- Plotly.js: gráficos interactivos.

## 8.3. Procesamiento de imágenes

- OpenCV.
- Herramientas OCR de código abierto.
- pix2tex u otra alternativa local, previa evaluación de precisión, recursos y licencia del modelo.

## 8.4. Almacenamiento

- SQLite para la primera versión local.
- PostgreSQL como alternativa para una futura arquitectura multiusuario, si se justifica.

## 8.5. Distribución

La estrategia de distribución se establece en **ME-013 — Estrategia de ejecución en PC y dispositivos móviles**, que adopta la Alternativa A (backend local en PC y frontend PWA) para la Etapa 1, con un instalador de escritorio como objetivo futuro.

Este anteproyecto no redefine esa decisión. Cualquier consulta sobre distribución deberá remitirse a ME-013.

# 9. ARQUITECTURA PROPUESTA

La arquitectura de MathEngine se define en **ME-007 — Arquitectura técnica detallada**, que establece las cuatro capas arquitectónicas (presentación, servicios, procesamiento matemático y almacenamiento) y las decisiones de comunicación entre ellas.

La estructura de carpetas y archivos se define en **ME-008 — Estructura del proyecto**.

La comunicación entre frontend y backend se define en **ME-009 — Contrato de API**.

Este anteproyecto no redefine la arquitectura. Cualquier consulta sobre capas, componentes o comunicación deberá remitirse a ME-007, ME-008 y ME-009.

# 10. PRESENTACIÓN DE RESULTADOS

Cada ejercicio deberá procurar mostrar:

1. **Interpretación:** expresión o problema identificado.
2. **Clasificación:** área matemática y tipo de ejercicio.
3. **Método:** procedimiento o teorema aplicado.
4. **Desarrollo:** pasos de resolución.
5. **Resultado:** respuesta matemática final.
6. **Unidades:** cuando corresponda.
7. **Verificación:** comprobación del resultado cuando sea posible.

Se contemplarán dos niveles de explicación:

- Modo resumido: procedimiento esencial y resultado.
- Modo detallado: desarrollo paso a paso y justificación matemática.

Se deberá distinguir entre resultados exactos, aproximaciones numéricas y soluciones que requieren condiciones adicionales.

La estructura de presentación de resultados se formaliza en **ME-009 — Contrato de API**, sección 8.

# 11. RECONOCIMIENTO DE EJERCICIOS MEDIANTE CÁMARA

El reconocimiento de imágenes seguirá el siguiente flujo:

1. Capturar una fotografía o seleccionar una imagen.
2. Recortar y corregir la imagen.
3. Mejorar contraste y legibilidad.
4. Reconocer el contenido matemático.
5. Convertirlo en una expresión editable.
6. Mostrar la interpretación al usuario.
7. Permitir corregir errores de reconocimiento.
8. Enviar el ejercicio al módulo correspondiente.
9. Presentar el procedimiento y el resultado.

La confirmación del usuario será obligatoria antes de resolver cuando exista incertidumbre en la interpretación.

# 12. POLÍTICA ECONÓMICA Y DE LICENCIAS

## 12.1. Política económica

El proyecto se desarrollará bajo una política de costos mínimos y preferencia por soluciones gratuitas.

Se establecen las siguientes restricciones:

- No contratar APIs comerciales para resolver operaciones matemáticas.
- No contratar servicios OCR de pago.
- No utilizar alojamiento en la nube de pago durante la etapa inicial.
- Priorizar bibliotecas gratuitas y de código abierto.
- Priorizar almacenamiento y procesamiento local.
- Evitar dependencias comerciales innecesarias.
- Evaluar cualquier costo potencial antes de incorporar una tecnología o servicio.

**Autorización económica:** ninguna herramienta, servicio, suscripción, licencia comercial o infraestructura de pago podrá incorporarse sin evaluación previa y aprobación expresa del Titular.

## 12.2. Licencia del software

MathEngine se distribuye bajo una **licencia de software propietario** (todos los derechos reservados), establecida formalmente en el archivo `LICENSE` en la raíz del proyecto.

La licencia propietaria establece:

- La titularidad exclusiva de BoxStone sobre el Software.
- La concesión de uso limitada, no exclusiva, no transferible y revocable.
- Las restricciones de copia, modificación, distribución, sublicenciamiento e ingeniería inversa.
- Las condiciones para contribuciones externas (cesión de derechos).
- La legislación aplicable (República del Perú).

## 12.3. Dependencias de terceros

MathEngine incorpora únicamente dependencias con licencias permisivas (MIT, BSD, Apache 2.0, PSF, dominio público) compatibles con la licencia propietaria del producto.

Las licencias de las dependencias se documentan en el archivo `THIRD_PARTY_NOTICES.md` en la raíz del proyecto.

Queda expresamente prohibida la incorporación de dependencias con licencia GPL, AGPL u otra licencia copyleft que obligue a liberar el código fuente, salvo autorización expresa y documentada del Titular.

## 12.4. Reserva de derechos

BoxStone mantiene todos los derechos sobre el código propio de MathEngine. Las bibliotecas de terceros conservan sus licencias originales y sus respectivos avisos de copyright.

# 13. SEGURIDAD Y CONFIABILIDAD MATEMÁTICA

La seguridad y la confiabilidad matemática se formalizan en **ME-010 — Norma de validación matemática y seguridad de entrada**, que establece:

- El modelo de validación en capas.
- Las reglas de parseo controlado y las listas blancas de símbolos, funciones y operaciones.
- El control de recursos mediante límites de tiempo y memoria.
- La clasificación uniforme de errores.
- Las reglas de verificación y trazabilidad.

Se complementa con **ME-011 — Política de pruebas y validación matemática**, que define los niveles de prueba, los criterios mínimos por módulo y la definición de módulo terminado.

Este anteproyecto no redefine esas normas. Cualquier consulta sobre validación, seguridad o pruebas deberá remitirse a ME-010 y ME-011.

# 14. METODOLOGÍA DE DESARROLLO

Se trabajará mediante etapas controladas, con aprobación documental antes de avanzar a la siguiente fase.

**Fase 1 — Análisis y planificación**
- Elaboración del anteproyecto.
- Identificación de necesidades.
- Definición de alcance.
- Requisitos funcionales y no funcionales.

**Fase 2 — Diseño**
- Arquitectura general.
- Diagramas de flujo.
- Diagramas de componentes.
- Estructura de directorios.
- Diseño de interfaces.
- Contratos de comunicación.

**Fase 3 — Preparación del entorno**
- Configuración de Python.
- Configuración del frontend.
- Dependencias.
- Entorno virtual.
- Repositorio Git.
- Pruebas iniciales.

**Fase 4 — Desarrollo del núcleo matemático**
- Implementación de motores.
- Validación de expresiones.
- Pruebas unitarias.
- Verificación de resultados.

**Fase 5 — Desarrollo de interfaz**
- Diseño adaptable.
- Editor de fórmulas.
- Panel de resultados.
- Gráficos interactivos.

**Fase 6 — Reconocimiento de imágenes**
- Captura e importación.
- Preprocesamiento.
- OCR.
- Corrección y confirmación.

**Fase 7 — Integración y pruebas**
- Integración de módulos.
- Pruebas funcionales.
- Pruebas de rendimiento.
- Pruebas de compatibilidad.

**Fase 8 — Distribución y documentación**
- Preparación de versión.
- Instalación.
- Manual de usuario.
- Manual técnico.
- Registro de cambios.

Cada fase deberá generar entregables verificables.

# 15. IDENTIDAD Y CONVENCIONES DEL PROYECTO

La identidad institucional y técnica será uniforme en todo el proyecto.

| Elemento | Convención |
|---|---|
| Titular | BoxStone |
| Proyecto | MathEngine |
| Identificador técnico | kjwank |
| Base de datos | `kjwank_mathengine` |
| Esquema PostgreSQL | `kjwank_mathengine` |
| API | `kjwank_mathengine_api` |
| Paquete Python | `kjwank_mathengine` |
| Archivo SQLite | `kjwank_mathengine.db` |
| Repositorio propuesto | `kjwank/MathEngine` |

Los identificadores anteriores son convenciones propuestas. La disponibilidad y titularidad de cualquier cuenta o repositorio externo deberán comprobarse antes de utilizarlo.

Los nombres técnicos podrán adaptarse a las restricciones de cada tecnología, manteniendo la identidad `kjwank`.

## 15.1. Aviso de derechos reservados

En los archivos fuente, documentación y entregables principales se utilizará, según corresponda, el aviso:

**MathEngine — Developed by BoxStone**
**Technical namespace: kjwank**
**© 2026 BoxStone. Todos los derechos reservados.**

Los formatos de archivo utilizarán la sintaxis de comentarios apropiada. No se modificarán archivos de terceros para atribuirles titularidad de BoxStone.

# 16. DOCUMENTACIÓN Y CONTROL DE VERSIONES

La documentación oficial del proyecto está compuesta por los siguientes documentos:

**Documentos de gestión y control**

- `README.md`
- `CHANGELOG.md`
- `CONTRIBUTING.md`
- `LICENSE` (licencia propietaria, aprobada — v1.0.0)
- `THIRD_PARTY_NOTICES.md` (avisos de terceros, aprobado — v1.0.0)
- `docs/ESTADO_PROYECTO.md`
- `docs/DECISIONES_TECNICAS.md`

**Documentos de análisis y diseño**

- `docs/ANTEPROYECTO.md` (ME-001)
- `docs/DIAGRAMAS.md` (ME-002)
- `docs/REQUERIMIENTOS.md` (ME-003)
- `docs/CASOS_DE_USO.md` (ME-004)
- `docs/DISENO_FUNCIONAL.md` (ME-005)
- `docs/MODULOS_MATEMATICOS.md` (ME-006)
- `docs/ARQUITECTURA.md` (ME-007)
- `docs/ESTRUCTURA.md` (ME-008)

**Documentos técnicos de referencia**

- `docs/CONTRATO_API.md` (ME-009)
- `docs/VALIDACION_MATEMATICA.md` (ME-010)
- `docs/POLITICA_PRUEBAS.md` (ME-011)
- `docs/CONVENCIONES_CODIGO.md` (ME-012)
- `docs/ESTRATEGIA_EJECUCION.md` (ME-013)

**Manuales**

- `docs/INSTALACION.md` (ME-014)
- `docs/MANUAL_TECNICO.md` (ME-015)
- `docs/MANUAL_USUARIO.md` (ME-016)

Se utilizará control de versiones mediante Git.

Se aplicará versionado semántico:

- MAJOR: cambios incompatibles o rediseños importantes.
- MINOR: nuevas funcionalidades compatibles.
- PATCH: correcciones y mejoras menores.

Cada actualización deberá quedar registrada en `CHANGELOG.md`, indicando fecha, versión, cambios y motivo.

# 17. RESULTADO ESPERADO

Al finalizar el desarrollo inicial, MathEngine deberá contar con:

- Aplicación funcional para computadora y dispositivos móviles compatibles.
- Motor matemático integrado.
- Módulos principales de cálculo.
- Resolución de ecuaciones diferenciales.
- Transformadas de Laplace y Fourier.
- Herramientas de física y métodos numéricos.
- Representaciones gráficas.
- Reconocimiento de ejercicios mediante imágenes.
- Procedimientos explicativos.
- Historial local.
- Documentación técnica y de usuario.
- Sistema de versiones y pruebas.

# 18. CONTROL DE APROBACIÓN

**Código:** ME-001
**Documento:** Anteproyecto de MathEngine
**Versión:** 1.3.0
**Estado:** Aprobado
**Fecha de aprobación:** 10 de noviembre de 2026

La aprobación de este documento autoriza el desarrollo de las siguientes etapas conforme a la metodología establecida en la sección 14.

La aprobación del anteproyecto no implica autorización automática para contratar servicios, adquirir licencias o asumir costos.

# 19. CONTROL DE VERSIONES

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 1.0.0 | 10/11/2026 | Creación del anteproyecto ME-001. |
| 1.1.0 | 10/11/2026 | Incorporación de la identidad BoxStone, la convención kjwank, la política de derechos reservados, la política de costos y las convenciones de nombres. |
| 1.2.0 | 10/11/2026 | Reemplazo de la sección 5 por referencia a ME-006; remisión de requisitos a ME-003; remisión de arquitectura a ME-007 y ME-008; remisión de distribución a ME-013; remisión de seguridad y pruebas a ME-010 y ME-011; actualización de la sección 16 con la lista real de documentos; unificación del estado a Aprobado; actualización de referencias cruzadas. |
| 1.3.0 | 10/11/2026 | Formalización de la licencia propietaria en la sección 12; incorporación de las subsecciones 12.2 (licencia del software), 12.3 (dependencias de terceros) y 12.4 (reserva de derechos); actualización de la sección 16 con `LICENSE` y `THIRD_PARTY_NOTICES.md` como documentos aprobados; ampliación de referencias cruzadas en el encabezado. |

---

**BOXSTONE**
**MathEngine — Plataforma de resolución matemática y científica para ingeniería**

© 2026 BoxStone. Todos los derechos reservados.