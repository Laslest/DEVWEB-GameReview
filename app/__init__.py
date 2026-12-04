from flask import Flask

from config import Config


def create_app(config_class=Config):
    """Cria e configura a aplicação Flask (padrão "application factory")."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    from .logging_config import configurar_log
    configurar_log(app)

    from .extensions import csrf, db, login_manager
    db.init_app(app)
    csrf.init_app(app)
    login_manager.init_app(app)

    # Importa os models para o SQLAlchemy conhecer as tabelas.
    from . import models  # noqa: F401

    from .filters import registrar_filtros
    registrar_filtros(app)

    from .routes import main
    app.register_blueprint(main)

    from .auth import auth
    app.register_blueprint(auth)

    from .admin import admin
    app.register_blueprint(admin)

    from .errors import registrar_erros
    registrar_erros(app)

    from .commands import registrar_comandos
    registrar_comandos(app)

    return app
