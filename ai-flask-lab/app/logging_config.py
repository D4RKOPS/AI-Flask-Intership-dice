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
