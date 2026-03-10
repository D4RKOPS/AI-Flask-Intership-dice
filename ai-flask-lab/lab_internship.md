## Lab Overview


Prompt:

*Ok I want to generate a lab for people to learn to code assisted by AI : 
The step recommended are, stack in Python local with visual studio code. Windows or MacOS Machines.
Please generate me a step by step command line to do this, and of course the files related generated as well, in order to test it with my local MacOS machine, create a virtual env to do this also. 
Step 1: - Prompt AI to create a Flask API - Run locally - Test endpoint 
Step 2: - Add logging - Add error handling - Improve structure 
Step 3: - Generate pytest tests - Run tests - Fix failures 
Step 4: - Generate README - Explain setup - Add usage examples*

---

Build a small Flask API and improve it step-by-step with AI:

1. Create API → run → test endpoint
2. Add logging + error handling + better structure
3. Add pytest tests → run tests → fix failures
4. Write a README with setup + usage examples

---

# 0) Prerequisites

**1. Python 3.10+ installed**

**MacOS**
Install Homebrew: 
From https://brew.sh/
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```
*Then install Python via Homebrew*
```bash
brew install python
python --version
3.13.0
```

**Windows**

*Download the installer:*
- *Go to the official Python.org downloads page for Windows.*
- *Download the latest stable Windows installer (e.g., "Windows installer (64-bit)" or "Windows x86-64 executable installer").*
- *Run the installer:*
- *Double-click the downloaded .exe file.
Crucially, on the first installation window, check the box that says "Add Python to PATH" or "Add Python 3.x to PATH". This ensures you can run Python from any command line directory.*
- *Click "Install Now" and follow the default installation prompts.*
- *Verify the installation in Command Prompt or PowerShell:
Open your command line interface (search for cmd in the Start menu or use PowerShell).*

**2. VS Code installed**
**MacOS**
*Install via Homebrew*
```bash
brew install --cask visual-studio-code
```

**Windows**

- Using winget (Recommended):
- Open PowerShell or Command Prompt as an administrator.
- Run the following command:
```powershell
winget install Microsoft.VisualStudioCode
```

Visual Studio Launch from the command line:
```
code .
```
- Open the Command Palette (press Cmd+Shift+P on Mac or Ctrl+Shift+P on Windows).
- Type shell command and select the command Shell Command: Install 'code' command in PATH.
- Restart your terminal for the changes to take effect. You can now type code . in any directory to open it in VS Code.


-- 
**VS Code extensions (recommended):**
  * Python (Microsoft)
  * Pylance
  * (Optional) GitHub Copilot / Cursor / Windsurf
---

# 1) Project setup (command line)

## macOS / Linux (Terminal)

```bash
mkdir ai-flask-lab
cd ai-flask-lab

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
```

## Windows (PowerShell)

```powershell
mkdir ai-flask-lab
cd ai-flask-lab

py -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
```

---

# 2) Create the project files

Create this structure:

```
ai-flask-lab/
  app/
    __init__.py
    main.py
    routes.py
    errors.py
    logging_config.py
  tests/
    test_health.py
    test_hello.py
    test_errors.py
  requirements.txt
  README.md
  .gitignore
```

### 2.1 `requirements.txt`

```txt
Flask==3.0.3
pytest==8.3.2
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 2.2 `.gitignore`

```gitignore
.venv/
__pycache__/
.pytest_cache/
*.pyc
.DS_Store
.vscode/
```

---

## Step 1 — Create a Flask API, run locally, test endpoint

### ✅ AI Prompt (what you tell Copilot/Cursor/Windsurf/ChatGPT)

Use this prompt verbatim:

```text
Create a small Flask API in Python with:
- GET /health returns {"status":"ok"}
- GET /hello returns {"message":"Hello from AI Flask Lab"}
Use an app factory pattern (create_app) and keep code in an app/ package.
```

(We already provide the “answer” files below so the lab runs even if AI struggles.)

## Step 1 Files

### 3.1 `app/__init__.py`

```python
from flask import Flask
from .routes import api
from .errors import register_error_handlers
from .logging_config import configure_logging


def create_app() -> Flask:
    app = Flask(__name__)

    configure_logging(app)
    app.register_blueprint(api)
    register_error_handlers(app)

    return app
```

### 3.2 `app/main.py`

```python
import os
from app import create_app

app = create_app()

if __name__ == "__main__":
    # Default: localhost:8000
    port = int(os.getenv("PORT", "8000"))
    app.run(host="127.0.0.1", port=port, debug=True)
```

### 3.3 `app/routes.py`

```python
from flask import Blueprint, jsonify

api = Blueprint("api", __name__)


@api.get("/health")
def health():
    return jsonify(status="ok")


@api.get("/hello")
def hello():
    return jsonify(message="Hello from AI Flask Lab")
```

## Run it

### macOS / Linux

```bash
python app/main.py
```

### Windows (PowerShell)

```powershell
python app\main.py
```

## Test endpoints

In another terminal:

```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/hello
```

Expected:

```json
{"status":"ok"}
{"message":"Hello from AI Flask Lab"}
```

---

## Step 2 — Add logging, error handling, improve structure

### ✅ AI Prompt (recommended)

```text
Enhance this Flask app:
1) Add structured logging for each request (method, path, status, duration_ms)
2) Add a custom error handler for 404 and 500 returning JSON:
   {"error": {"type": "...", "message": "..."}}
3) Add an example endpoint GET /divide?a=10&b=2 that returns {"result": 5.0}
   - Validate inputs, and if b == 0 return a 400 JSON error.
Keep code clean and separated into files.
```

## Step 2 Files

### 4.1 `app/logging_config.py`

```python
import logging
import time
from flask import Flask, request


def configure_logging(app: Flask) -> None:
    # Basic app logger setup
    app.logger.setLevel(logging.INFO)

    @app.before_request
    def _start_timer():
        request._start_time = time.time()  # type: ignore[attr-defined]

    @app.after_request
    def _log_request(response):
        start = getattr(request, "_start_time", None)
        duration_ms = None
        if start is not None:
            duration_ms = int((time.time() - start) * 1000)

        app.logger.info(
            "request method=%s path=%s status=%s duration_ms=%s",
            request.method,
            request.path,
            response.status_code,
            duration_ms,
        )
        return response
```

### 4.2 `app/errors.py`

```python
from flask import Flask, jsonify


def register_error_handlers(app: Flask) -> None:
    @app.errorhandler(404)
    def not_found(_err):
        return jsonify(error={"type": "not_found", "message": "Route not found"}), 404

    @app.errorhandler(500)
    def internal_error(_err):
        return (
            jsonify(error={"type": "internal_error", "message": "Unexpected error"}),
            500,
        )
```

### 4.3 Update `app/routes.py` (add `/divide`)

```python
from flask import Blueprint, jsonify, request

api = Blueprint("api", __name__)


@api.get("/health")
def health():
    return jsonify(status="ok")


@api.get("/hello")
def hello():
    return jsonify(message="Hello from AI Flask Lab")


@api.get("/divide")
def divide():
    # Validate query parameters
    a_raw = request.args.get("a")
    b_raw = request.args.get("b")

    if a_raw is None or b_raw is None:
        return (
            jsonify(error={"type": "bad_request", "message": "Missing query params a, b"}),
            400,
        )

    try:
        a = float(a_raw)
        b = float(b_raw)
    except ValueError:
        return (
            jsonify(error={"type": "bad_request", "message": "a and b must be numbers"}),
            400,
        )

    if b == 0:
        return (
            jsonify(error={"type": "bad_request", "message": "b must not be 0"}),
            400,
        )

    return jsonify(result=a / b)
```

## Test Step 2

Restart server, then:

```bash
curl "http://127.0.0.1:8000/divide?a=10&b=2"
curl "http://127.0.0.1:8000/divide?a=10&b=0"
curl "http://127.0.0.1:8000/does-not-exist"
```

---

## Step 3 — Generate pytest tests, run tests, fix failures

### ✅ AI Prompt

```text
Write pytest tests for this Flask app using the Flask test client:
- /health returns 200 and {"status":"ok"}
- /hello returns 200 and includes "Hello"
- /divide works for valid numbers
- /divide returns 400 for missing params
- /divide returns 400 for b=0
- unknown route returns 404 with JSON error.type == "not_found"
```

## Step 3 Files

### 5.1 `tests/test_health.py`

```python
from app import create_app

def test_health_ok():
    app = create_app()
    client = app.test_client()

    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}
```

### 5.2 `tests/test_hello.py`

```python
from app import create_app

def test_hello_message():
    app = create_app()
    client = app.test_client()

    res = client.get("/hello")
    assert res.status_code == 200
    data = res.get_json()
    assert "message" in data
    assert "Hello" in data["message"]
```

### 5.3 `tests/test_errors.py`

```python
from app import create_app

def test_divide_valid():
    app = create_app()
    client = app.test_client()

    res = client.get("/divide?a=10&b=2")
    assert res.status_code == 200
    assert res.get_json() == {"result": 5.0}

def test_divide_missing_params():
    app = create_app()
    client = app.test_client()

    res = client.get("/divide?a=10")
    assert res.status_code == 400
    data = res.get_json()
    assert data["error"]["type"] == "bad_request"

def test_divide_b_zero():
    app = create_app()
    client = app.test_client()

    res = client.get("/divide?a=10&b=0")
    assert res.status_code == 400
    data = res.get_json()
    assert data["error"]["type"] == "bad_request"

def test_unknown_route_404():
    app = create_app()
    client = app.test_client()

    res = client.get("/nope")
    assert res.status_code == 404
    data = res.get_json()
    assert data["error"]["type"] == "not_found"
```

## Run tests

```bash
pytest -v
```

If anything fails, the “AI-assisted” part is: **paste the failing assertion + output into the AI tool** and ask it to fix the implementation or test.

---

## Step 4 — Generate README with setup + usage examples

### ✅ AI Prompt

```text
Write a README.md for this Flask project:
- Prerequisites
- Setup with virtualenv
- Install dependencies
- Run server
- Example curl commands for /health /hello /divide
- Run tests
Keep it concise.
```

## Step 4 File

### 6.1 `README.md`

````markdown
# AI Flask Lab

Small Flask API built as a hands-on lab to learn AI-assisted development.

## Prerequisites
- Python 3.10+
- VS Code (recommended)

## Setup (virtual environment)

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
````

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run locally

```bash
python app/main.py
```

Server runs on: `http://127.0.0.1:8000`

## Endpoints

### Health

```bash
curl http://127.0.0.1:8000/health
```

### Hello

```bash
curl http://127.0.0.1:8000/hello
```

### Divide

```bash
curl "http://127.0.0.1:8000/divide?a=10&b=2"
curl "http://127.0.0.1:8000/divide?a=10&b=0"
```

## Run tests

```bash
pytest -v
```

```

---

# Optional: VS Code tips for the lab

1) Open the folder in VS Code  
2) Select interpreter: **.venv**  
3) Run tests from Testing panel (pytest)  
4) Use AI assistant:
   - “Explain this error”
   - “Refactor this function”
   - “Add docstring + types”
   - “Generate test cases”

---

```
