import click
from flask import current_app

from .extensions import db
from .models import Usuario


def registrar_comandos(app):
    """Registra comandos extras no CLI do Flask (flask <comando>)."""

    @app.cli.command("init-db")
    def init_db():
        """Cria todas as tabelas do banco de dados."""
        db.create_all()
        current_app.logger.info("Tabelas criadas/verificadas no banco de dados")
        click.echo("Banco de dados inicializado.")

    @app.cli.command("create-admin")
    def create_admin():
        """Cria o usuário administrador definido no .env."""
        email = current_app.config["ADMIN_EMAIL"]
        if Usuario.query.filter_by(email=email).first():
            click.echo(f"Administrador {email} já existe.")
            return
        admin = Usuario(nome="Administrador", email=email, is_admin=True)
        admin.set_senha(current_app.config["ADMIN_PASSWORD"])
        db.session.add(admin)
        db.session.commit()
        current_app.logger.info("Administrador %s criado", email)
        click.echo(f"Administrador {email} criado.")
