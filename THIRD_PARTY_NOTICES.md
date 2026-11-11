# BOXSTONE
# AVISOS DE TERCEROS
## MathEngine — Plataforma de resolución matemática y científica para ingeniería

**Titular del proyecto:** BoxStone
**Identificador técnico:** kjwank
**Producto:** MathEngine
**Versión del documento:** 1.0.0
**Fecha:** 10 de noviembre de 2026

© 2026 BoxStone. Todos los derechos reservados.

---

# 1. PROPÓSITO

Este documento cumple una doble finalidad:

1. **Cumplimiento legal:** reconocer y respetar las licencias de las bibliotecas, frameworks y componentes de terceros utilizados por MathEngine.
2. **Trazabilidad técnica:** dejar constancia de que todas las dependencias del proyecto son compatibles con la licencia propietaria de MathEngine (ver archivo `LICENSE`).

MathEngine se distribuye bajo una **licencia propietaria** (todos los derechos reservados). Las dependencias listadas en este documento conservan sus licencias originales y **no se ven afectadas** por la licencia propietaria del producto.

# 2. PRINCIPIO DE COMPATIBILIDAD

MathEngine **solo incorpora dependencias con licencias permisivas** (MIT, BSD, Apache 2.0, PSF, dominio público) que permiten su uso en productos comerciales y propietarios.

Queda **expresamente prohibida** la incorporación de cualquier dependencia con licencia **GPL, AGPL u otra licencia copyleft** que obligue a liberar el código fuente de MathEngine, salvo autorización expresa y documentada del Titular (ver `LICENSE`, sección 5.6).

# 3. DEPENDENCIAS DEL BACKEND

| Dependencia | Versión de referencia | Licencia | Tipo | ¿Compatible con propietaria? | ¿Requiere atribución? |
|-------------|----------------------|----------|------|------------------------------|------------------------|
| **Python** | 3.11+ | PSF License | Permisiva | ✅ Sí | Sí (aviso de copyright de la PSF) |
| **FastAPI** | 0.100+ | MIT | Permisiva | ✅ Sí | Sí (aviso de copyright de Sebastián Ramírez) |
| **SymPy** | 1.12+ | BSD-3-Clause | Permisiva | ✅ Sí | Sí (aviso de copyright del SymPy Development Team) |
| **NumPy** | 1.26+ | BSD-3-Clause | Permisiva | ✅ Sí | Sí (aviso de copyright de NumPy Developers) |
| **SciPy** | 1.11+ | BSD-3-Clause | Permisiva | ✅ Sí | Sí (aviso de copyright de SciPy Developers) |
| **mpmath** | 1.3+ | BSD-3-Clause | Permisiva | ✅ Sí | Sí (aviso de copyright de Fredrik Johansson y colaboradores) |
| **Pint** | 0.23+ | BSD-3-Clause | Permisiva | ✅ Sí | Sí (aviso de copyright de Hernan E. Grecco y colaboradores) |
| **Matplotlib** | 3.8+ | PSF-based (BSD-compatible) | Permisiva | ✅ Sí | Sí (aviso de copyright de Matplotlib Development Team) |
| **OpenCV** | 4.8+ | Apache 2.0 | Permisiva | ✅ Sí | Sí (aviso de copyright de OpenCV Foundation) |
| **pix2tex** | 0.1+ | MIT | Permisiva | ✅ Sí (ver nota 3.1) | Sí (aviso de copyright de Lukas Blecher) |

## 3.1. Nota sobre pix2tex

`pix2tex` se distribuye bajo licencia **MIT** en su versión de código abierto. Sin embargo, algunos modelos preentrenados o servicios asociados podrían tener términos adicionales. **Antes de incorporar `pix2tex` en una versión comercial de MathEngine, se deberá verificar la licencia específica del modelo que se utilice.**

Esta verificación queda registrada como pendiente en `docs/ESTADO_PROYECTO.md` y deberá resolverse antes de la distribución comercial del producto.

# 4. DEPENDENCIAS DEL FRONTEND

| Dependencia | Versión de referencia | Licencia | Tipo | ¿Compatible con propietaria? | ¿Requiere atribución? |
|-------------|----------------------|----------|------|------------------------------|------------------------|
| **React** | 18+ | MIT | Permisiva | ✅ Sí | Sí (aviso de copyright de Meta Platforms) |
| **TypeScript** | 5+ | Apache 2.0 | Permisiva | ✅ Sí | Sí (aviso de copyright de Microsoft) |
| **Vite** | 5+ | MIT | Permisiva | ✅ Sí | Sí (aviso de copyright de Evan You y colaboradores) |
| **KaTeX** | 0.16+ | MIT | Permisiva | ✅ Sí | Sí (aviso de copyright de Khan Academy) |
| **Plotly.js** | 2.27+ | MIT | Permisiva | ✅ Sí | Sí (aviso de copyright de Plotly, Inc.) |
| **Tailwind CSS** | 3.4+ | MIT | Permisiva | ✅ Sí | Sí (aviso de copyright de Tailwind Labs) |
| **TanStack Query** | 5+ | MIT | Permisiva | ✅ Sí | Sí (aviso de copyright de TanStack) |
| **Recharts** | 2.10+ | MIT | Permisiva | ✅ Sí | Sí (aviso de copyright de Recharts Group) |

# 5. BASES DE DATOS

| Dependencia | Versión de referencia | Licencia | Tipo | ¿Compatible con propietaria? | ¿Requiere atribución? |
|-------------|----------------------|----------|------|------------------------------|------------------------|
| **SQLite** | 3.40+ | Dominio público | Permisiva | ✅ Sí | No (no requiere licencia) |
| **PostgreSQL** | 15+ | PostgreSQL License (similar a BSD/MIT) | Permisiva | ✅ Sí | Sí (aviso de copyright de PGDG) |

# 6. HERRAMIENTAS DE DESARROLLO

Las siguientes herramientas se utilizan **únicamente durante el desarrollo y las pruebas** y **no se distribuyen** con el producto final. Se incluyen aquí por transparencia y para facilitar auditorías técnicas.

| Herramienta | Función | Licencia |
|-------------|---------|----------|
| **ruff** | Linting y formateo (Python) | MIT |
| **mypy** | Tipado estático (Python) | MIT |
| **pytest** | Pruebas unitarias (Python) | MIT |
| **pytest-cov** | Cobertura de pruebas (Python) | MIT |
| **ESLint** | Linting (TypeScript/JavaScript) | MIT |
| **Prettier** | Formateo (TypeScript/JavaScript) | MIT |
| **Vitest** | Pruebas unitarias (Frontend) | MIT |
| **Git** | Control de versiones | GPL-2.0 (uso como herramienta, no se distribuye) |

**Nota:** Git se utiliza como herramienta de desarrollo y no forma parte del producto distribuido. Su licencia GPL-2.0 no afecta a la licencia propietaria de MathEngine porque no se enlaza ni se distribuye con el Software.

# 7. OBLIGACIONES DE ATRIBUCIÓN

Para cumplir con las licencias permisivas de las dependencias, MathEngine debe conservar los avisos de copyright originales. Estos avisos se encuentran en:

- Los archivos `LICENSE` o `COPYING` dentro de cada paquete instalado.
- Los metadatos de los paquetes (por ejemplo, en `pip` o `npm`).

Cuando MathEngine se distribuya en forma binaria o empaquetada, se deberá incluir una copia de este documento `THIRD_PARTY_NOTICES.md` junto con el Software, o bien un enlace visible a él desde la interfaz de la aplicación.

# 8. PROCEDIMIENTO PARA NUEVAS DEPENDENCIAS

Antes de incorporar cualquier nueva dependencia al proyecto, se deberá:

1. **Verificar su licencia** en el repositorio oficial o en el registro del paquete (`PyPI`, `npm`, etc.).
2. **Confirmar que es una licencia permisiva** (MIT, BSD, Apache 2.0, PSF, dominio público) o que, siendo otra, sea expresamente autorizada por el Titular.
3. **Registrar la dependencia en este documento** (`THIRD_PARTY_NOTICES.md`) con su licencia y su compatibilidad.
4. **Actualizar la versión del documento** y registrar el cambio en `CHANGELOG.md`.

Ninguna dependencia podrá incorporarse al proyecto sin cumplir este procedimiento.

# 9. DECLARACIÓN DE CUMPLIMIENTO

BoxStone declara que:

1. Todas las dependencias listadas en este documento son compatibles con la licencia propietaria de MathEngine.
2. No se ha incorporado ninguna dependencia con licencia GPL, AGPL u otra licencia copyleft que obligue a liberar el código fuente de MathEngine.
3. Se conservan los avisos de copyright originales de cada dependencia.
4. Este documento se actualizará cada vez que se incorpore, elimine o actualice una dependencia.

# 10. CONTROL DE VERSIONES

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 1.0.0 | 10/11/2026 | Creación del documento de avisos de terceros con el inventario inicial de dependencias del backend, frontend, bases de datos y herramientas de desarrollo. |

# 11. ESTADO DEL DOCUMENTO

**Estado actual:** Aprobado.

Este documento ha sido revisado y aprobado por BoxStone y constituye la referencia oficial de avisos de terceros de MathEngine.

Las modificaciones posteriores deberán registrarse en el control de versiones y en `CHANGELOG.md`.

---

**BOXSTONE**
Titular y responsable del proyecto MathEngine.

© 2026 BoxStone. Todos los derechos reservados.