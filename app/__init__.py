from flask import Flask


def create_app():
    """Cria e configura a aplicação Flask (padrão "application factory")."""
    app = Flask(__name__)

    from .routes import main
    app.register_blueprint(main)

    return app
