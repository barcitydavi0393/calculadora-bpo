# Calculadora BPO v1

La **Calculadora BPO** es una herramienta financiera cuya finalidad es ayudar a los usuarios a conocer el monto aproximado de su salario en un periodo determinado.

## Estado del proyecto (v1 / En evolución)

### Backend (Python + FastAPI)
- Lógica de cálculo quincenal basada en la ley colombiana (`pago_quincenal`).
- Clasificación de recargos aplicables por turno.
- Consideración de días de descanso y ausencias (justificadas e injustificadas).
- Precisión financiera a través de la librería `Decimal`.

### Frontend (React + Vite)
- Formulario interactivo (`src/App.jsx`) para ingreso de información requerida para el cálculo final (`salario_base`, `fecha_inicio`, `fecha_fin`, `hora_inicio`, `hora_salida`, `dias_descanso`, `dias_ausencia`).
- Petición `POST` hacia FastAPI.

### En progreso
- Refinamiento de estilos y presentación visual.
- Implementación de base de datos y sistema de usuarios.

## Arquitectura y Stack
- **Backend:** Python, FastAPI, Pydantic, Uvicorn, `Decimal`, `holidays`.
- **Frontend:** React, Vite, JavaScript.

## Estructura del proyecto
- `backend/`: `main.py` (API FastAPI y esquemas), `funciones.py` (lógica de cálculo de nómina), `constantes.py`, `prueba.py` y `requirements.txt`.
- `frontend/`: `src/App.jsx`, `src/main.jsx`, estilos (`App.css`, `index.css`), `package.json` y configuración de Vite.
- `.gitignore`: exclusión de entornos virtuales, dependencias, cachés y archivos locales.

## Ejecución en local

### 1. Backend (FastAPI)
1. Ubícate en la carpeta `backend` y activa tu entorno virtual (`venv`).
2. Instala las dependencias: `pip install -r requirements.txt`.
3. Inicia el servidor: `python -m uvicorn main:app --reload`.

### 2. Frontend (React + Vite)
1. Ubícate en la carpeta `frontend`.
2. Instala las dependencias: `npm install`.
3. Inicia la aplicación: `npm run dev`.
