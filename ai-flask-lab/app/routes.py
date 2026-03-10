import os
import random

from flask import Blueprint, jsonify, request, send_from_directory

api = Blueprint("api", __name__)

FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontend")


@api.get("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@api.get("/health")
def health():
    return jsonify(status="ok")


@api.get("/roll")
def roll():
    faces_raw = request.args.get("faces")

    if faces_raw is None:
        return (
            jsonify(
                error={
                    "type": "bad_request",
                    "message": "Missing required query parameter: faces",
                }
            ),
            400,
        )

    try:
        faces = int(faces_raw)
    except ValueError:
        return (
            jsonify(
                error={
                    "type": "bad_request",
                    "message": "Parameter faces must be an integer",
                }
            ),
            400,
        )

    if faces < 2:
        return (
            jsonify(
                error={
                    "type": "bad_request",
                    "message": "Parameter faces must be at least 2",
                }
            ),
            400,
        )

    result = random.randint(1, faces)
    return jsonify(result=result, faces=faces)


@api.get("/run-tests")
def run_tests():
    import subprocess
    import sys
    import os

    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/", "-v", "--tb=short", "--no-header"],
        capture_output=True,
        text=True,
        cwd=project_root,
    )

    output = proc.stdout + proc.stderr
    passed = output.count(" PASSED")
    failed = output.count(" FAILED")

    return jsonify(
        output=output,
        passed=passed,
        failed=failed,
        exit_code=proc.returncode,
    )
