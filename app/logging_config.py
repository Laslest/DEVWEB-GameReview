import logging
import os
from logging.handlers import RotatingFileHandler

from flask import request

FORMATO = "%(asctime)s [%(levelname)s] %(name)s (%(module)s:%(lineno)d): %(message)s"


def configurar_log(app):
    """Configura o log da aplicação: arquivo logs/savepoint.log + console."""
    os.makedirs(app.config["LOG_DIR"], exist_ok=True)
    nivel = getattr(logging, app.config["LOG_LEVEL"], logging.INFO)

    # Arquivo com rotação: no máximo 1 MB por arquivo, mantém 5 antigos.
    arquivo = RotatingFileHandler(
        os.path.join(app.config["LOG_DIR"], "savepoint.log"),
        maxBytes=1_000_000,
        backupCount=5,
        encoding="utf-8",
    )
    arquivo.setFormatter(logging.Formatter(FORMATO))
    arquivo.setLevel(nivel)

    console = logging.StreamHandler()
    console.setFormatter(logging.Formatter(FORMATO))
    console.setLevel(nivel)

    app.logger.handlers.clear()
    app.logger.addHandler(arquivo)
    app.logger.addHandler(console)
    app.logger.setLevel(nivel)
    app.logger.propagate = False

    @app.before_request
    def registrar_requisicao():
        # Ignora arquivos estáticos para não poluir o log.
        if request.endpoint != "static":
            app.logger.debug("%s %s (endpoint=%s, ip=%s)", request.method,
                             request.path, request.endpoint, request.remote_addr)

    app.logger.info("Aplicação SavePoint iniciada (nível de log: %s)", app.config["LOG_LEVEL"])
