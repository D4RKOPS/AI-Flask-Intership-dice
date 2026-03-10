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
