# BOXSTONE

# MathEngine — Plataforma de resolución matemática y científica para ingeniería

**Titular del proyecto:** BoxStone
**Identificador técnico:** kjwank
**Versión del documento:** 2.0.0
**Fecha:** 05 de diciembre de 2026
**Estado del proyecto:** Fase Alfa (Funcional)

© 2026 BoxStone. Todos los derechos reservados.

---

## 1. Descripción general

MathEngine es una plataforma de cálculo matemático, análisis científico y resolución de problemas de ingeniería. Su finalidad es proporcionar herramientas para resolver ejercicios de matemáticas avanzadas, física y disciplinas relacionadas con las ciencias aplicadas.

**Enfoque educativo:** MathEngine no se limita a entregar respuestas; genera **procedimientos paso a paso** para que el estudiante comprenda cómo se obtiene el resultado. Además, incluye un **editor visual matemático** (MathLive) y **graficación interactiva** (Plotly).

---

## 2. Estado actual del proyecto

¡El proyecto ya está en funcionamiento! Actualmente cuenta con:

| Característica                                 | Estado                                  |
| :--------------------------------------------- | :-------------------------------------- |
| **Backend (FastAPI + SymPy)**                  | ✅ Funcional (11 endpoints, 200+ tests) |
| **Frontend (React + MathLive + KaTeX)**        | ✅ Funcional                            |
| **Pasos a paso (Álgebra, Cálculo, L. Lineal)** | ✅ Funcional                            |
| **Graficación interactiva (Plotly)**           | ✅ Funcional                            |
| **Historial de operaciones (SQLite)**          | ⏳ Pendiente                            |
| **OCR (Reconocimiento de imágenes)**           | ⏳ Pendiente                            |

---

## 3. Stack técnico

| Capa                          | Tecnología                                |
| :---------------------------- | :---------------------------------------- |
| **Backend**                   | Python 3.14 + FastAPI                     |
| **Frontend**                  | React + TypeScript + Vite                 |
| **Editor Visual**             | **MathLive** (Notación LaTeX interactiva) |
| **Motor matemático**          | SymPy, NumPy, SciPy, mpmath               |
| **Representación y Gráficos** | KaTeX, **Plotly.js**                      |
| **Base de datos**             | SQLite (previsto para historial)          |
| **Pruebas**                   | pytest, pytest-cov, httpx2                |

Todas las tecnologías son gratuitas y de código abierto, con licencias permisivas (MIT, BSD, Apache 2.0, PSF o dominio público) compatibles con la licencia propietaria del producto.

---

## 4. Funcionalidades implementadas (Módulos)

### 4.1. Álgebra (ME-M01)

- **Simplificar** expresiones algebraicas.
- **Factorizar** polinomios.
- **Expandir** productos notables.
- **Resolver** ecuaciones lineales y cuadráticas (mostrando fórmula general y discriminante).

### 4.2. Cálculo (ME-M02, ME-M03)

- **Derivar** funciones (con reglas de la suma, producto, cadena y potencia).
- **Límites** (laterales y al infinito).
- **Integrales indefinidas** (paso a paso usando `manualintegrate`).
- **Integrales definidas** (incluyendo impropias).
- **Graficación** de funciones interactivas.

### 4.3. Álgebra Lineal (ME-M06)

- **Determinantes** (regla de Sarrus y cofactores).
- **Matriz Inversa** (método de la adjunta).
- **Sistemas de Ecuaciones** (Eliminación de Gauss-Jordan paso a paso).

---

## 5. Estructura del proyecto

```text
MathEngine/
├── backend/                  # Código del backend (Python + FastAPI)
│   ├── app/
│   │   ├── api/              # Endpoints REST
│   │   ├── core/             # Configuración y errores
│   │   ├── engines/          # Motores matemáticos (álgebra, cálculo, etc.)
│   │   ├── schemas/          # Modelos Pydantic
│   │   └── main.py           # Punto de entrada
│   ├── tests/                # Pruebas unitarias y de integración (200+)
│   └── requirements.txt
├── frontend/                 # Código del frontend (React + TypeScript)
│   ├── src/
│   │   ├── api/              # Clientes HTTP
│   │   ├── components/       # Componentes UI (MathEditor, GraphViewer, etc.)
│   │   ├── pages/            # Páginas principales (Algebra, Calculus, etc.)
│   │   ├── lib/              # Utilidades (conversor LaTeX -> Python)
│   │   └── types/            # Tipos de TypeScript
│   └── package.json
├── docs/                     # Documentación técnica y de diseño
├── CHANGELOG.md
├── LICENSE
└── README.md
```

---

## 6. Requisitos para ejecutar el proyecto

- **Python:** 3.14 o superior.
- **Node.js:** v22 LTS o superior (probado con v26).
- **Git** para el control de versiones.

---

## 7. Cómo ejecutar el proyecto (Modo Desarrollo)

Para ejecutar MathEngine, necesitas abrir **dos terminales** en la raíz del proyecto.

### Terminal 1: Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

_(El backend estará disponible en `http://127.0.0.1:8000`)_

### Terminal 2: Frontend

```powershell
cd frontend
npm install
npm run dev
```

_(El frontend estará disponible en `http://localhost:5173`)_

> **Nota:** Para acceder desde un dispositivo móvil en la misma red Wi-Fi, usa la dirección IP local de tu computadora (ej. `http://192.168.x.x:5173`).

---

## 8. Pruebas unitarias

El backend cuenta con una suite de más de 200 pruebas automatizadas y una cobertura superior al 90%.

Para ejecutarlas:

```powershell
cd backend
pytest tests -v
pytest --cov=app --cov-report=term-missing
```

---

## 9. Advertencias generales

1. MathEngine es una herramienta de apoyo al estudio y al trabajo profesional. No sustituye el análisis, la verificación ni el criterio del usuario.
2. Cuando un resultado sea aproximado, la aplicación lo indicará expresamente.
3. En el módulo de matemática aplicada a ingeniería biomédica (ME-M20), la herramienta no realiza interpretación clínica ni sustituye la evaluación de un profesional de la salud.

---

## 10. Licencia

MathEngine se distribuye bajo una **licencia de software propietario** (todos los derechos reservados).

© 2026 BoxStone. Todos los derechos reservados.

La licencia completa se encuentra en el archivo `LICENSE` en la raíz del repositorio.

---

**BOXSTONE**
**MathEngine — Plataforma de resolución matemática y científica para ingeniería**
