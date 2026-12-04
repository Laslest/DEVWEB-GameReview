from flask import render_template, request

from .extensions import db


def registrar_erros(app):
    """Páginas de erro personalizadas, com registro no log."""

    @app.errorhandler(403)
    def proibido(erro):
        app.logger.warning("403 em %s", request.path)
        return render_template("erro.html", codigo=403,
                               mensagem="Você não tem permissão para acessar esta página."), 403

    @app.errorhandler(404)
    def nao_encontrado(erro):
        app.logger.info("404 em %s", request.path)
        return render_template("erro.html", codigo=404,
                               mensagem="A página que você procurou não existe ou foi removida."), 404

    @app.errorhandler(500)
    def erro_interno(erro):
        # Desfaz qualquer transação pela metade. O Flask já grava o traceback
        # completo no log; aqui registramos um resumo para facilitar a busca.
        db.session.rollback()
        causa = getattr(erro, "original_exception", erro)
        app.logger.error("Erro 500 em %s: %r", request.path, causa)
        return render_template("erro.html", codigo=500,
                               mensagem="Algo deu errado do nosso lado. Tente novamente em instantes."), 500
