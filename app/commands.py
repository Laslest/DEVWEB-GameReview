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

    @app.cli.command("seed")
    def seed():
        """Popula o banco com as notícias e reviews do Trabalho 1."""
        from datetime import datetime, timedelta

        from .models import Noticia, Review
        from .seed_data import NOTICIAS, REVIEWS
        from .utils import slugify

        agora = datetime.now()
        criados = 0
        for dados in NOTICIAS:
            dados = dict(dados)
            slug = slugify(dados["titulo"])
            if Noticia.query.filter_by(slug=slug).first():
                continue
            horas = dados.pop("horas_atras")
            db.session.add(Noticia(slug=slug, publicado_em=agora - timedelta(hours=horas), **dados))
            criados += 1
        for dados in REVIEWS:
            dados = dict(dados)
            slug = slugify(dados["jogo"])
            if Review.query.filter_by(slug=slug).first():
                continue
            horas = dados.pop("horas_atras")
            db.session.add(Review(slug=slug, publicado_em=agora - timedelta(hours=horas), **dados))
            criados += 1
        db.session.commit()
        current_app.logger.info("Seed concluído: %d registros criados", criados)
        click.echo(f"{criados} registros criados.")
