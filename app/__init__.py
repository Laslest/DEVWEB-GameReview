from flask import Flask

from config import Config


def create_app(config_class=Config):
    """Cria e configura a aplicação Flask (padrão "application factory")."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    from .logging_config import configurar_log
    configurar_log(app)

    from .routes import main
    app.register_blueprint(main)

    return app
