# 🎲 Dado Virtual — AI Flask Lab

API REST en Flask que simula el lanzamiento de dados virtuales, con frontend interactivo en HTML/CSS/JS y suite de tests con pytest.

---

## Prerrequisitos

| Herramienta | Versión mínima |
|-------------|---------------|
| Python | 3.10 |
| pip | incluido con Python |
| VS Code | cualquier versión reciente (recomendado) |

---

## Estructura del proyecto

```
ai-flask-lab/
├── app/
│   ├── __init__.py        # Fábrica de la app: CORS, logging, blueprint, manejo de errores
│   ├── errors.py          # Handlers JSON para errores 404 y 500
│   ├── logging_config.py  # Logging estructurado por cada request (método, path, status, duración)
│   ├── main.py            # Punto de entrada — arranca el servidor en el puerto 8000
│   └── routes.py          # Rutas: GET /  GET /health  GET /roll  GET /run-tests
├── frontend/
│   └── index.html         # Frontend completo (HTML + CSS + JS) servido por Flask
├── tests/
│   ├── test_health.py     # Test del endpoint /health
│   └── test_roll.py       # 5 tests para el endpoint /roll
├── requirements.txt
└── README.md
```

---

## Cómo funciona el proyecto

### Backend (Flask)

El servidor expone cuatro rutas:

| Ruta | Método | Descripción |
|------|--------|-------------|
| `/` | GET | Sirve el frontend (`frontend/index.html`) |
| `/health` | GET | Verifica que el servidor está activo |
| `/roll?faces=N` | GET | Lanza un dado de N caras y devuelve el resultado |
| `/run-tests` | GET | Ejecuta la suite de pytest y devuelve el output |

El logging registra cada request con método, path, status HTTP y duración en milisegundos.
Los errores 404 y 500 devuelven siempre JSON en lugar de HTML.
CORS está habilitado para que el frontend pueda consumir la API sin restricciones.

### Frontend (`frontend/index.html`)

El frontend es un único archivo HTML servido por Flask en `/`.
Incluye:

- **Dado 3D animado** — gira en CSS 3D (`preserve-3d`) con números parpadeantes mientras espera la respuesta del backend. Al terminar la animación muestra el resultado real con un efecto de rebote.
- **Presets rápidos** — botones d4, d6, d8, d10, d12, d20, d100 que auto-rellenan el campo de caras.
- **Campo personalizado** — permite escribir cualquier entero ≥ 2.
- **Botón "Girar el dado"** — también se puede activar haciendo clic directamente sobre el dado o pulsando Enter.
- **Historial de tiradas** — muestra las últimas 8 tiradas como chips (aparece tras la primera tirada).
- **Runner de pytest integrado** — el botón "Ejecutar pytest" llama a `/run-tests` y muestra el output en verde (todo OK) o rojo (algún fallo), sin salir del navegador.

---

## Setup

### 1 — Crear y activar el entorno virtual

**Windows (PowerShell)**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2 — Instalar dependencias

```powershell
pip install -r requirements.txt
```

Dependencias instaladas: `Flask 3.0.3`, `flask-cors 4.0.1`, `pytest 8.3.2`

---

## ▶ Ejecutar el servidor

> **Este es el único comando necesario para levantar todo el proyecto.**

```powershell
python app/main.py
```

Deberías ver en la terminal:

```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:8000
Press CTRL+C to quit
```

---

## 🌐 Abrir el frontend

Con el servidor corriendo, abre tu navegador y entra a:

```
http://127.0.0.1:8000/
```

> ⚠️ El servidor **debe estar corriendo** antes de abrir el navegador.
> Si ves un error de conexión, verifica que `python app/main.py` está activo en tu terminal.

### Cómo usar el frontend paso a paso

1. **Selecciona el tipo de dado** — haz clic en uno de los presets (d4, d6, d8…) o escribe directamente el número de caras en el campo.
2. **Haz clic en "🎲 Girar el dado"** (o pulsa Enter, o haz clic sobre el dado 3D).
3. El dado girará en pantalla con números parpadeantes mientras consulta al backend.
4. Al terminar la animación, el dado muestra el número obtenido y aparece el resultado debajo.
5. El botón cambia a **"🎲 Girar otra vez"** — puedes repetir cuantas veces quieras.
6. Cada tirada se agrega al historial en la parte inferior.
7. Para correr los tests sin salir del navegador, haz clic en **"▶ Ejecutar pytest"**.

---

## 🔌 Referencia de la API

### `GET /roll`

Lanza un dado de N caras y devuelve un número aleatorio entre 1 y N.

| Parámetro | Tipo | Reglas |
|-----------|------|--------|
| `faces` | entero | requerido · debe ser ≥ 2 |

**Éxito — 200**
```json
{ "faces": 6, "result": 4 }
```

**Errores — 400**
```json
{ "error": { "type": "bad_request", "message": "Missing required query parameter: faces" } }
{ "error": { "type": "bad_request", "message": "Parameter faces must be an integer" } }
{ "error": { "type": "bad_request", "message": "Parameter faces must be at least 2" } }
```

**Ruta no encontrada — 404**
```json
{ "error": { "type": "not_found", "message": "Route not found" } }
```

### `GET /health`
```json
{ "status": "ok" }
```

### `GET /run-tests`
```json
{ "output": "...", "passed": 6, "failed": 0, "exit_code": 0 }
```

---

## 🧪 Ejemplos con curl

```bash
# Tirada estándar con un d6
curl "http://127.0.0.1:8000/roll?faces=6"

# Tirada con un d20
curl "http://127.0.0.1:8000/roll?faces=20"

# Parámetro faltante → 400
curl "http://127.0.0.1:8000/roll"

# Valor no numérico → 400
curl "http://127.0.0.1:8000/roll?faces=abc"

# Caras insuficientes → 400
curl "http://127.0.0.1:8000/roll?faces=1"

# Health check
curl "http://127.0.0.1:8000/health"

# Ejecutar tests desde curl
curl "http://127.0.0.1:8000/run-tests"
```

---

## 🧪 Ejecutar los tests desde la terminal

Con el entorno virtual activo:

```bash
pytest
```

O con más detalle:

```bash
pytest tests/ -v
```

Salida esperada:

```
collected 6 items

tests/test_health.py::test_health_ok PASSED                              [ 16%]
tests/test_roll.py::test_roll_valid_faces_6 PASSED                       [ 33%]
tests/test_roll.py::test_roll_missing_faces_returns_400 PASSED           [ 50%]
tests/test_roll.py::test_roll_faces_1_returns_400 PASSED                 [ 66%]
tests/test_roll.py::test_roll_non_numeric_faces_returns_400 PASSED       [ 83%]
tests/test_roll.py::test_unknown_route_returns_404_json PASSED           [100%]

6 passed in 0.XXs
```

### Qué cubre cada test

| Test | Qué verifica |
|------|-------------|
| `test_health_ok` | `GET /health` → 200 con `{"status":"ok"}` |
| `test_roll_valid_faces_6` | `GET /roll?faces=6` → 200, resultado entre 1 y 6 |
| `test_roll_missing_faces_returns_400` | `GET /roll` sin parámetro → 400 `bad_request` |
| `test_roll_faces_1_returns_400` | `GET /roll?faces=1` → 400 `bad_request` (mínimo es 2) |
| `test_roll_non_numeric_faces_returns_400` | `GET /roll?faces=abc` → 400 `bad_request` |
| `test_unknown_route_returns_404_json` | `GET /nonexistent` → 404 con JSON `{"error":{"type":"not_found"}}` |
