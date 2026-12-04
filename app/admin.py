from functools import wraps

from flask import Blueprint, abort, current_app, flash, redirect, render_template, url_for
from flask_login import current_user, login_required

from .extensions import db
from .forms import NoticiaForm, ReviewForm
from .models import Comentario, Inscricao, Noticia, Review, Usuario
from .utils import slugify

admin = Blueprint("admin", __name__, url_prefix="/admin")


def admin_required(view):
    """Permite acesso apenas a usuários logados com is_admin=True."""
    @wraps(view)
    @login_required
    def wrapper(*args, **kwargs):
        if not current_user.is_admin:
            current_app.logger.warning("Acesso negado à área admin para %s", current_user.email)
            abort(403)
        return view(*args, **kwargs)
    return wrapper


def slug_unico(modelo, texto, ignorar_id=None):
    """Gera um slug que ainda não existe na tabela (adiciona -2, -3... se preciso)."""
    base = slugify(texto)
    slug, n = base, 2
    while True:
        existente = db.session.scalar(db.select(modelo).filter_by(slug=slug))
        if not existente or existente.id == ignorar_id:
            return slug
        slug, n = f"{base}-{n}", n + 1


@admin.route("/")
@admin_required
def painel():
    totais = {
        "Notícias": db.session.scalar(db.select(db.func.count(Noticia.id))),
        "Reviews": db.session.scalar(db.select(db.func.count(Review.id))),
        "Usuários": db.session.scalar(db.select(db.func.count(Usuario.id))),
        "Comentários": db.session.scalar(db.select(db.func.count(Comentario.id))),
        "Inscritos": db.session.scalar(db.select(db.func.count(Inscricao.id))),
    }
    noticias = db.session.scalars(db.select(Noticia).order_by(Noticia.publicado_em.desc())).all()
    reviews = db.session.scalars(db.select(Review).order_by(Review.publicado_em.desc())).all()
    inscritos = db.session.scalars(db.select(Inscricao).order_by(Inscricao.criado_em.desc())).all()
    return render_template("admin/painel.html", totais=totais, noticias=noticias,
                           reviews=reviews, inscritos=inscritos)


@admin.route("/noticias/nova", methods=["GET", "POST"])
@admin_required
def nova_noticia():
    form = NoticiaForm()
    if form.validate_on_submit():
        noticia = Noticia(slug=slug_unico(Noticia, form.titulo.data))
        form.populate_obj(noticia)
        db.session.add(noticia)
        db.session.commit()
        current_app.logger.info("Notícia criada: %s (por %s)", noticia.slug, current_user.email)
        flash("Notícia publicada!", "success")
        return redirect(url_for("main.noticia", slug=noticia.slug))
    return render_template("admin/form.html", form=form, titulo="Nova notícia")


def preencher_review(review, form):
    """Copia os dados do form para a review (plataformas vira texto "pc ps5")."""
    for campo in ("jogo", "titulo", "genero", "nota", "autor", "resumo", "conteudo", "imagem"):
        setattr(review, campo, getattr(form, campo).data)
    review.plataformas = " ".join(form.plataformas.data)


@admin.route("/reviews/nova", methods=["GET", "POST"])
@admin_required
def nova_review():
    form = ReviewForm()
    if form.validate_on_submit():
        review = Review(slug=slug_unico(Review, form.jogo.data))
        preencher_review(review, form)
        db.session.add(review)
        db.session.commit()
        current_app.logger.info("Review criada: %s nota=%s (por %s)",
                                review.slug, review.nota, current_user.email)
        flash("Review publicada!", "success")
        return redirect(url_for("main.review", slug=review.slug))
    return render_template("admin/form.html", form=form, titulo="Nova review")


@admin.route("/noticias/<int:noticia_id>/editar", methods=["GET", "POST"])
@admin_required
def editar_noticia(noticia_id):
    noticia = db.get_or_404(Noticia, noticia_id)
    form = NoticiaForm(obj=noticia)
    if form.validate_on_submit():
        form.populate_obj(noticia)
        db.session.commit()
        current_app.logger.info("Notícia editada: %s (por %s)", noticia.slug, current_user.email)
        flash("Notícia atualizada.", "success")
        return redirect(url_for("main.noticia", slug=noticia.slug))
    return render_template("admin/form.html", form=form, titulo="Editar notícia")


@admin.route("/noticias/<int:noticia_id>/excluir", methods=["POST"])
@admin_required
def excluir_noticia(noticia_id):
    noticia = db.get_or_404(Noticia, noticia_id)
    db.session.delete(noticia)
    db.session.commit()
    current_app.logger.info("Notícia excluída: %s (por %s)", noticia.slug, current_user.email)
    flash("Notícia excluída.", "info")
    return redirect(url_for("admin.painel"))


@admin.route("/reviews/<int:review_id>/editar", methods=["GET", "POST"])
@admin_required
def editar_review(review_id):
    review = db.get_or_404(Review, review_id)
    form = ReviewForm(obj=review)
    if not form.is_submitted():
        # No banco é texto ("pc ps5"); no form é uma lista de checkboxes.
        form.plataformas.data = review.lista_plataformas
    if form.validate_on_submit():
        preencher_review(review, form)
        db.session.commit()
        current_app.logger.info("Review editada: %s (por %s)", review.slug, current_user.email)
        flash("Review atualizada.", "success")
        return redirect(url_for("main.review", slug=review.slug))
    return render_template("admin/form.html", form=form, titulo="Editar review")


@admin.route("/reviews/<int:review_id>/excluir", methods=["POST"])
@admin_required
def excluir_review(review_id):
    review = db.get_or_404(Review, review_id)
    db.session.delete(review)
    db.session.commit()
    current_app.logger.info("Review excluída: %s (por %s)", review.slug, current_user.email)
    flash("Review excluída (os comentários dela também).", "info")
    return redirect(url_for("admin.painel"))
