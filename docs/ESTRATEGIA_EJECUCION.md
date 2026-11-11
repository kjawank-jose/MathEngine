# BOXSTONE
# MathEngine — ESTRATEGIA DE EJECUCIÓN EN PC Y DISPOSITIVOS MÓVILES

**Código:** ME-013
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
**Documento relacionado:** ME-010 — Norma de validación matemática y seguridad de entrada
**Documento relacionado:** ME-011 — Política de pruebas y validación matemática
**Documento relacionado:** ME-012 — Convenciones de código y estilo
**Documento relacionado:** LICENSE — Licencia de software propietario
**Documento relacionado:** THIRD_PARTY_NOTICES.md — Avisos de terceros

**Titular del proyecto:** BoxStone
**Identificador técnico:** kjwank

© 2026 BoxStone. Todos los derechos reservados.

---

# 1. PROPÓSITO

Definir la estrategia oficial de ejecución de MathEngine en computadoras y dispositivos móviles, estableciendo la modalidad principal, el alcance del funcionamiento sin conexión, la forma de distribución, el mecanismo de comunicación entre frontend y backend, y el objetivo futuro de ejecución autónoma en dispositivos móviles.

Este documento resuelve las decisiones que ME-007 dejó pendientes en su sección 7 y en su sección 12, y constituye la base para la elaboración del contrato de API (ME-009) y de la norma de validación matemática (ME-010).

# 2. ALCANCE

Este documento comprende:

- La modalidad principal de ejecución en PC y dispositivos móviles.
- El alcance del funcionamiento sin conexión.
- La estrategia de distribución e instalación.
- El mecanismo de comunicación entre frontend y backend.
- Los requisitos mínimos orientativos de hardware.
- El objetivo futuro de ejecución autónoma en dispositivos móviles.
- La justificación de las alternativas descartadas.
- La relación entre la modalidad de distribución y la licencia propietaria del producto.

No comprende:

- El contrato detallado de la API (documento ME-009).
- Las convenciones de código (documento ME-012).
- La política de pruebas (documento ME-011).
- El detalle de implementación de cada módulo matemático.
- Los términos legales completos de la licencia (documento `LICENSE`).

# 3. PRINCIPIOS APLICABLES

Esta estrategia respeta los principios establecidos en ME-007:

1. Procesamiento local como principio de diseño.
2. Prioridad por herramientas gratuitas y de código abierto.
3. Compatibilidad con PC y dispositivos móviles.
4. Independencia de servicios externos de pago.
5. Separación entre presentación, servicios y procesamiento.
6. Seguridad y control de ejecución.
7. Eficiencia en el consumo de recursos.
8. Cumplimiento de las licencias de terceros.

# 4. DECISIÓN 1 — MODALIDAD PRINCIPAL DE EJECUCIÓN

## 4.1. Alternativas evaluadas

### Alternativa A — Backend local en PC y frontend PWA

- El frontend se ejecuta en el navegador como aplicación web progresiva (PWA).
- El backend Python/FastAPI se ejecuta localmente en la computadora.
- El procesamiento matemático se realiza en la computadora.
- Los dispositivos móviles acceden al backend a través de la red local.
- No requiere servicios externos ni infraestructura de pago.

### Alternativa B — Aplicación móvil con Python empaquetado

- El backend Python se empaqueta dentro de una aplicación móvil.
- El procesamiento ocurre en el propio dispositivo móvil.
- No depende de una computadora externa.

### Alternativa C — Procesamiento íntegro en el navegador mediante WebAssembly

- El frontend y el procesamiento matemático se ejecutan en el navegador.
- Se apoya en bibliotecas compatibles con WebAssembly (por ejemplo, Pyodide).
- Puede funcionar sin backend y sin conexión.

## 4.2. Comparación

| Criterio | Alternativa A | Alternativa B | Alternativa C |
|----------|---------------|---------------|---------------|
| Uso de SymPy, NumPy, SciPy completos | Sí | Parcial | Limitado |
| Compatibilidad con PC y móvil | Alta | Media | Alta |
| Complejidad de implementación | Baja | Alta | Media-alta |
| Consumo de recursos en móvil | Bajo | Alto | Muy alto |
| Dependencia de la computadora encendida | Sí (en móvil) | No | No |
| Dependencia de servicios externos | No | No | No |
| Costo económico | Nulo | Nulo | Nulo |
| Madurez de las bibliotecas involucradas | Alta | Media | Media |
| Facilidad de mantenimiento | Alta | Baja | Media |

## 4.3. Decisión adoptada

Se adopta la **Alternativa A** como modalidad principal de ejecución para la Etapa 1.

Justificación:

1. Permite utilizar el conjunto completo de bibliotecas científicas de Python sin restricciones de empaquetado ni de WebAssembly.
2. Mantiene coherencia con el principio de procesamiento local.
3. No introduce dependencias de servicios externos ni costos.
4. Simplifica el desarrollo y el mantenimiento durante la Etapa 1.
5. Permite que los dispositivos móviles accedan al sistema a través de la red local sin instalaciones adicionales.

La Alternativa C se mantiene como línea de evaluación futura para un posible modo degradado sin backend. La Alternativa B se considera objetivo futuro para lograr la ejecución autónoma en dispositivos móviles, conforme a la sección 10.1.

# 5. DECISIÓN 2 — ALCANCE DEL FUNCIONAMIENTO SIN CONEXIÓN

## 5.1. Alternativas evaluadas

### Alternativa A — Caché de la interfaz y cálculo con backend local

- La PWA almacena en caché los recursos de la interfaz para abrirse sin conexión a Internet.
- Los cálculos requieren que el backend local esté disponible.
- El funcionamiento sin Internet no implica funcionamiento sin backend.

### Alternativa B — Funcionamiento sin conexión total en el dispositivo móvil

- Requiere empaquetar el motor matemático en el dispositivo.
- Implica las mismas limitaciones técnicas que la Alternativa B de la Decisión 1.

### Alternativa C — Sin soporte de funcionamiento sin conexión

- Toda operación requiere conexión.
- Contradice el principio de procesamiento local.

## 5.2. Decisión adoptada

Se adopta la **Alternativa A** para la Etapa 1.

Justificación:

1. Permite abrir la aplicación sin conexión a Internet.
2. Mantiene el procesamiento matemático en el entorno controlado del backend local.
3. No obliga a comprometer la capacidad del motor matemático.
4. Deja abierta la posibilidad de incorporar en el futuro un modo degradado basado en la Alternativa C de la Decisión 1.

La Alternativa B se considera objetivo futuro no bloqueante, alineado con la ejecución autónoma en dispositivos móviles descrita en la sección 10.1. La Alternativa C se descarta.

# 6. DECISIÓN 3 — DISTRIBUCIÓN E INSTALACIÓN

## 6.1. Alternativas evaluadas

### Alternativa A — Distribución local mediante repositorio y script de instalación

- El usuario obtiene el proyecto desde el repositorio.
- La instalación se realiza mediante un script documentado.
- Requiere conocimientos básicos de terminal.

### Alternativa B — Instalador de escritorio

- Se genera un instalador ejecutable que incluye backend y frontend.
- No requiere conocimientos técnicos por parte del usuario final.

### Alternativa C — Contenedor Docker

- El sistema se distribuye como imagen de contenedor.
- Requiere Docker instalado.

### Alternativa D — Hosting en la nube

- El backend se despliega en un servicio en la nube.
- Contradice el principio de procesamiento local y añade dependencia externa.

## 6.2. Decisión adoptada

Se adopta la **Alternativa A** para la Etapa 1, con la **Alternativa B** como objetivo futuro para la versión estable.

Justificación:

1. Es la opción más simple y rápida para iniciar la implementación.
2. No impone dependencias adicionales al usuario.
3. Permite validar la arquitectura antes de invertir en empaquetado.
4. Deja preparado el camino para un instalador de escritorio en una etapa posterior.

La Alternativa C se reserva como opción opcional para usuarios avanzados y no se adopta como mecanismo principal. La Alternativa D se descarta por su contradicción con los principios de ME-007.

## 6.3. Relación con la licencia propietaria

MathEngine se distribuye bajo una **licencia de software propietario** (todos los derechos reservados), establecida en el archivo `LICENSE`.

Cualquier modalidad de distribución que se adopte en el futuro deberá ser compatible con dicha licencia:

1. La distribución del binario, instalador o paquete deberá ir acompañada del archivo `LICENSE`.
2. Deberá incluirse una copia de `THIRD_PARTY_NOTICES.md` o un enlace visible a él desde la interfaz de la aplicación.
3. No se podrá distribuir el código fuente salvo autorización expresa del Titular.
4. Las modalidades que impliquen publicación del código (por ejemplo, publicación en un repositorio público) solo podrán realizarse si el Titular decide relicenciar el producto.

La Alternativa D (hosting en la nube) queda descartada no solo por el principio de procesamiento local, sino también porque implicaría exponer el Software fuera del control directo del usuario, en contradicción con los términos de la licencia propietaria.

# 7. DECISIÓN 4 — COMUNICACIÓN ENTRE FRONTEND Y BACKEND

## 7.1. Alternativas evaluadas

### Alternativa A — API REST sobre HTTP local

- El frontend envía solicitudes HTTP con formato JSON al backend.
- El backend responde con resultados estructurados.
- Comunicación simple, ampliamente soportada y fácil de documentar.

### Alternativa B — WebSocket

- Comunicación bidireccional persistente.
- Útil para operaciones prolongadas o para transmitir pasos de resolución en tiempo real.

### Alternativa C — Comunicación por IPC nativo

- Aplicable únicamente si el frontend y el backend se empaquetan como una sola aplicación.
- No aplica a la Alternativa A de la Decisión 1.

## 7.2. Decisión adoptada

Se adopta la **Alternativa A** como mecanismo principal de comunicación.

Justificación:

1. Satisface los requisitos actuales de interacción.
2. Es sencilla de implementar, documentar y probar.
3. Facilita el desarrollo paralelo del backend y del frontend.
4. Permite incorporar WebSocket en el futuro para módulos específicos sin rediseñar la arquitectura.

La Alternativa B se reserva para módulos que requieran transmisión progresiva, como la simulación o la resolución paso a paso de cálculos prolongados. La Alternativa C se descarta por no aplicar a la modalidad adoptada.

# 8. DIRECCIONAMIENTO Y ACCESO

## 8.1. En la computadora

- El backend escucha en `http://localhost:8000` durante el desarrollo.
- El frontend se sirve en `http://localhost:5173` durante el desarrollo.
- El navegador del usuario accede a la interfaz mediante la dirección del frontend.

## 8.2. Desde dispositivos móviles en red local

- El backend deberá aceptar conexiones desde la red local.
- El frontend PWA deberá ser accesible mediante la dirección IP local de la computadora.
- El usuario deberá habilitar el acceso correspondiente en el cortafuegos cuando sea necesario.
- El acceso estará limitado a la red local mientras no se establezca otra modalidad.

## 8.3. Consideraciones de seguridad

- No se expondrá el backend a Internet en esta etapa.
- Se aplicarán las medidas de validación y control de ejecución definidas en ME-007 y en ME-010.
- El acceso a la API requerirá las validaciones establecidas en el contrato de API (ME-009).

# 9. REQUISITOS MÍNIMOS ORIENTATIVOS DE HARDWARE

Los siguientes valores son orientativos y podrán ajustarse tras las pruebas de rendimiento.

## 9.1. Computadora

| Componente | Mínimo | Recomendado |
|------------|--------|-------------|
| Procesador | 2 núcleos | 4 núcleos |
| Memoria RAM | 4 GB | 8 GB |
| Espacio en disco | 1 GB libre | 2 GB libres |
| Sistema operativo | Windows 10, Linux o macOS actualizado | Última versión estable |
| Python | 3.10 o superior | 3.11 o superior |
| Navegador | Versión actual de Chrome, Edge o Firefox | Última versión estable |

## 9.2. Dispositivo móvil

| Componente | Mínimo | Recomendado |
|------------|--------|-------------|
| Sistema operativo | Android 9 o iOS 14 | Versión actual |
| Navegador | Versión actual | Última versión estable |
| Memoria RAM | 3 GB | 4 GB o superior |
| Conexión | Red local al backend | Red local estable |

En la Etapa 1, el dispositivo móvil no ejecuta el motor matemático. Su consumo de recursos corresponde únicamente a la interfaz. Los requisitos podrán revisarse cuando se implemente la ejecución autónoma descrita en la sección 10.1.

# 10. LÍMITES DE ESTA ETAPA

1. El sistema no requiere conexión a Internet. Sin embargo, en dispositivos móviles requiere que el backend local esté disponible en la misma red, ya que el motor matemático se ejecuta en la computadora.
2. El sistema no se distribuirá mediante tiendas de aplicaciones en esta etapa.
3. El sistema no se expondrá a Internet.
4. El funcionamiento sin conexión se limita a la apertura de la interfaz.
5. La instalación requerirá seguir la documentación correspondiente.
6. La distribución del Software deberá cumplir los términos de la licencia propietaria (`LICENSE`).

Estos límites podrán revisarse en etapas posteriores conforme a ME-007 y a este documento.

## 10.1. Objetivo futuro — ejecución autónoma en dispositivos móviles

Se establece como objetivo futuro que tanto la computadora como el dispositivo móvil puedan ejecutar MathEngine de forma autónoma, sin que el móvil dependa de la computadora.

Este objetivo se implementará después de que las pruebas iniciales de la Etapa 1 confirmen el funcionamiento del núcleo matemático y de la arquitectura adoptada.

Las alternativas técnicas para lograr la ejecución autónoma en dispositivos móviles son:

- **Empaquetado de Python en la aplicación móvil** (Alternativa B de la Decisión 1).
- **Procesamiento en el navegador mediante WebAssembly** (Alternativa C de la Decisión 1).

La selección definitiva entre estas alternativas se realizará mediante una evaluación técnica posterior, que deberá documentarse conforme al procedimiento de control de cambios.

Criterios que deberá cumplir la ejecución autónoma en móvil:

1. Utilizar el mismo conjunto de módulos matemáticos que la versión de PC, o una parte claramente definida de ellos.
2. Mantener los principios de validación y seguridad establecidos en ME-007 y ME-010.
3. Conservar la coherencia en la presentación de resultados y en la clasificación de errores.
4. No introducir dependencias de servicios externos de pago.
5. Documentar las limitaciones específicas de la ejecución en móvil.
6. Cumplir con los términos de la licencia propietaria (`LICENSE`).

# 11. RIESGOS IDENTIFICADOS

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| El backend no está disponible cuando el usuario desea calcular | Medio | Documentar el requisito de mantener la computadora activa; el objetivo futuro de ejecución autónoma elimina este riesgo |
| Configuración del cortafuegos impide el acceso desde móviles | Bajo | Documentar los pasos en el manual de instalación |
| Consumo elevado de recursos en cálculos complejos | Medio | Aplicar límites de tiempo y memoria definidos en ME-010 |
| Dependencia de la red local en la Etapa 1 | Bajo | El uso principal previsto es en el hogar o en un entorno controlado |
| Cambios futuros en navegadores o en PWA | Bajo | Mantener actualizadas las dependencias y revisar periódicamente la compatibilidad |
| Complejidad de la ejecución autónoma en móvil | Medio | Evaluar con pruebas antes de comprometer una alternativa; mantener la Etapa 1 estable como referencia |
| Distribución de un binario sin `LICENSE` o sin `THIRD_PARTY_NOTICES.md` | Alto | Incluir ambos documentos en todo paquete distribuido; verificarlo en el procedimiento de release |

# 12. DECISIONES PENDIENTES

1. Definición del contrato de API (ME-009). **Resuelto.**
2. Definición de la norma de validación matemática (ME-010). **Resuelto.**
3. Selección del mecanismo definitivo de instalación para la versión estable.
4. Evaluación técnica de las alternativas para la ejecución autónoma en dispositivos móviles, conforme a la sección 10.1.
5. Definición del orden en que se abordará la ejecución autónoma tras la Etapa 1.
6. Licencia del proyecto. **Resuelto: licencia propietaria (`LICENSE` v1.0.0).**

# 13. CONTROL DE VERSIONES

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 0.1.0 | 10/11/2026 | Creación del documento de estrategia de ejecución en PC y dispositivos móviles. |
| 0.2.0 | 10/11/2026 | Incorporación del objetivo futuro de ejecución autónoma en dispositivos móviles y ajuste del alcance del funcionamiento sin conexión. |
| 1.0.0 | 10/11/2026 | Aprobación formal de la estrategia de ejecución. |
| 1.1.0 | 10/11/2026 | Incorporación de la subsección 6.3 (relación con la licencia propietaria); actualización de la sección 10 (límites) y de la sección 11 (riesgos) con la obligación de incluir `LICENSE` y `THIRD_PARTY_NOTICES.md` en toda distribución; actualización de la sección 12 con las decisiones resueltas; ampliación de referencias cruzadas en el encabezado. |

# 14. ESTADO DEL DOCUMENTO

**Estado actual:** Aprobado.

Este documento ha sido revisado y aprobado por BoxStone y constituye la referencia oficial de la estrategia de ejecución de MathEngine.

Las modificaciones posteriores deberán registrarse en el control de versiones y en `CHANGELOG.md`.

---

**BOXSTONE**
Titular y responsable del proyecto MathEngine.

© 2026 BoxStone. Todos los derechos reservados.