from datetime import datetime

from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from .extensions import db, login_manager


class Usuario(UserMixin, db.Model):
    """Leitor cadastrado no site (pode comentar) ou administrador (publica conteúdo)."""

    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    senha_hash = db.Column(db.String(256), nullable=False)
    is_admin = db.Column(db.Boolean, default=False, nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.now, nullable=False)

    comentarios = db.relationship("Comentario", back_populates="usuario",
                                  cascade="all, delete-orphan")

    def set_senha(self, senha):
        self.senha_hash = generate_password_hash(senha)

    def verifica_senha(self, senha):
        return check_password_hash(self.senha_hash, senha)

    def __repr__(self):
        return f"<Usuario {self.email}>"


@login_manager.user_loader
def carregar_usuario(usuario_id):
    """Usado pelo Flask-Login para recuperar o usuário salvo na sessão."""
    return db.session.get(Usuario, int(usuario_id))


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


class Review(db.Model):
    """Análise de um jogo, com nota de 0 a 10."""

    __tablename__ = "reviews"

    id = db.Column(db.Integer, primary_key=True)
    jogo = db.Column(db.String(120), nullable=False)
    titulo = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(220), unique=True, nullable=False, index=True)
    genero = db.Column(db.String(40), nullable=False)
    nota = db.Column(db.Float, nullable=False)
    resumo = db.Column(db.String(300), nullable=False)
    conteudo = db.Column(db.Text, nullable=False)
    # Plataformas separadas por espaço, ex.: "pc ps5"
    plataformas = db.Column(db.String(80), nullable=False)
    autor = db.Column(db.String(80), nullable=False)
    imagem = db.Column(db.String(80), default="controller.svg", nullable=False)
    publicado_em = db.Column(db.DateTime, default=datetime.now, nullable=False, index=True)

    comentarios = db.relationship("Comentario", back_populates="review",
                                  cascade="all, delete-orphan",
                                  order_by="Comentario.criado_em.desc()")

    NOMES_PLATAFORMAS = {"pc": "PC", "ps5": "PS5", "xbox": "Xbox", "switch": "Switch"}

    @property
    def lista_plataformas(self):
        return self.plataformas.split()

    @property
    def nota_formatada(self):
        """Nota no formato brasileiro: 8.6 -> "8,6"."""
        return f"{self.nota:.1f}".replace(".", ",")

    def __repr__(self):
        return f"<Review {self.slug}>"


class Comentario(db.Model):
    """Comentário de um usuário em uma review."""

    __tablename__ = "comentarios"

    id = db.Column(db.Integer, primary_key=True)
    texto = db.Column(db.Text, nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.now, nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)
    review_id = db.Column(db.Integer, db.ForeignKey("reviews.id"), nullable=False)

    usuario = db.relationship("Usuario", back_populates="comentarios")
    review = db.relationship("Review", back_populates="comentarios")

    def __repr__(self):
        return f"<Comentario {self.id} em review {self.review_id}>"


class Inscricao(db.Model):
    """E-mail cadastrado na newsletter."""

    __tablename__ = "inscricoes"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.now, nullable=False)

    def __repr__(self):
        return f"<Inscricao {self.email}>"
