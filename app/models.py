from datetime import datetime

from werkzeug.security import check_password_hash, generate_password_hash

from .extensions import db


class Usuario(db.Model):
    """Leitor cadastrado no site (pode comentar) ou administrador (publica conteúdo)."""

    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    senha_hash = db.Column(db.String(256), nullable=False)
    is_admin = db.Column(db.Boolean, default=False, nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.now, nullable=False)

    def set_senha(self, senha):
        self.senha_hash = generate_password_hash(senha)

    def verifica_senha(self, senha):
        return check_password_hash(self.senha_hash, senha)

    def __repr__(self):
        return f"<Usuario {self.email}>"


class Noticia(db.Model):
    """Notícia publicada no portal."""

    __tablename__ = "noticias"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(220), unique=True, nullable=False, index=True)
    categoria = db.Column(db.String(40), nullable=False, index=True)
    resumo = db.Column(db.String(300), nullable=False)
    conteudo = db.Column(db.Text, nullable=False)
    autor = db.Column(db.String(80), nullable=False)
    imagem = db.Column(db.String(80), default="controller.svg", nullable=False)
    leitura_min = db.Column(db.Integer, default=4, nullable=False)
    destaque = db.Column(db.Boolean, default=False, nullable=False)
    publicado_em = db.Column(db.DateTime, default=datetime.now, nullable=False, index=True)

    def __repr__(self):
        return f"<Noticia {self.slug}>"
