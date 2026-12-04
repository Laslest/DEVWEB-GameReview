from urllib.parse import urlparse

from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from .extensions import db
from .forms import ComentarioForm, NewsletterForm
from .models import Comentario, Inscricao, Noticia, Review

main = Blueprint("main", __name__)


def destino_seguro(url):
    """Só aceita redirecionar para caminhos internos do próprio site."""
    if url and url.startswith("/") and not urlparse(url).netloc and not url.startswith("//"):
        return url
    return url_for("main.index")


@main.app_context_processor
def injetar_formularios():
    # Disponibiliza o form da newsletter em todos os templates (ele fica no rodapé).
    return {"newsletter_form": NewsletterForm()}


@main.route("/")
def index():
    recentes = db.select(Noticia).order_by(Noticia.publicado_em.desc())
    destaques = db.session.scalars(recentes.where(Noticia.destaque.is_(True)).limit(3)).all()
    ids_destaque = [n.id for n in destaques]

    outras = db.session.scalars(recentes.where(Noticia.id.not_in(ids_destaque)).limit(6)).all()
    reviews_recentes = db.session.scalars(
        db.select(Review).order_by(Review.publicado_em.desc()).limit(3)).all()
    melhores = db.session.scalars(db.select(Review).order_by(Review.nota.desc()).limit(4)).all()

    return render_template("index.html",
                           destaques=destaques,
                           em_alta=db.session.scalars(recentes.limit(3)).all(),
                           ultimas=outras[:3],
                           mais=outras[3:6],
                           reviews_recentes=reviews_recentes,
                           melhores=melhores)


@main.route("/noticias")
def noticias():
    categoria = request.args.get("categoria")
    pagina = request.args.get("pagina", 1, type=int)

    consulta = db.select(Noticia).order_by(Noticia.publicado_em.desc())
    if categoria:
        consulta = consulta.where(Noticia.categoria == categoria)

    paginacao = db.paginate(consulta, page=pagina,
                            per_page=current_app.config["ITENS_POR_PAGINA"], error_out=False)
    categorias = db.session.execute(
        db.select(Noticia.categoria, db.func.count(Noticia.id))
        .group_by(Noticia.categoria).order_by(Noticia.categoria)
    ).all()

    current_app.logger.debug("Listando notícias: categoria=%s, página=%s, total=%s",
                             categoria, pagina, paginacao.total)
    return render_template("noticias.html", paginacao=paginacao,
                           categoria=categoria, categorias=categorias)


@main.route("/noticias/<slug>")
def noticia(slug):
    item = db.first_or_404(db.select(Noticia).filter_by(slug=slug))
    relacionadas = db.session.scalars(
        db.select(Noticia).where(Noticia.categoria == item.categoria, Noticia.id != item.id)
        .order_by(Noticia.publicado_em.desc()).limit(3)
    ).all()
    return render_template("noticia.html", noticia=item, relacionadas=relacionadas)


@main.route("/reviews")
def reviews():
    plataforma = request.args.get("plataforma", "todos")

    consulta = db.select(Review).order_by(Review.publicado_em.desc())
    if plataforma in Review.NOMES_PLATAFORMAS:
        # plataformas é um texto como "pc ps5"; o espaço extra evita falsos positivos.
        consulta = consulta.where((" " + Review.plataformas + " ").contains(f" {plataforma} "))
    else:
        plataforma = "todos"

    itens = db.session.scalars(consulta).all()
    current_app.logger.debug("Listando reviews: plataforma=%s, total=%d", plataforma, len(itens))
    return render_template("reviews.html", reviews=itens, plataforma=plataforma,
                           plataformas=Review.NOMES_PLATAFORMAS)


@main.route("/reviews/<slug>", methods=["GET", "POST"])
def review(slug):
    item = db.first_or_404(db.select(Review).filter_by(slug=slug))
    form = ComentarioForm()

    if form.validate_on_submit():
        if not current_user.is_authenticated:
            flash("Faça login para comentar.", "warning")
            return redirect(url_for("auth.login", next=request.path))
        comentario = Comentario(texto=form.texto.data.strip(), usuario=current_user, review=item)
        db.session.add(comentario)
        db.session.commit()
        current_app.logger.info("Comentário %s criado por %s na review %s",
                                comentario.id, current_user.email, item.slug)
        flash("Comentário publicado!", "success")
        return redirect(url_for("main.review", slug=slug, _anchor="comentarios"))

    return render_template("review.html", review=item, form=form)


@main.route("/comentarios/<int:comentario_id>/excluir", methods=["POST"])
@login_required
def excluir_comentario(comentario_id):
    comentario = db.get_or_404(Comentario, comentario_id)
    if comentario.usuario_id != current_user.id and not current_user.is_admin:
        current_app.logger.warning("Usuário %s tentou excluir comentário %s de outra pessoa",
                                   current_user.email, comentario_id)
        abort(403)
    slug = comentario.review.slug
    db.session.delete(comentario)
    db.session.commit()
    current_app.logger.info("Comentário %s excluído por %s", comentario_id, current_user.email)
    flash("Comentário excluído.", "info")
    return redirect(url_for("main.review", slug=slug, _anchor="comentarios"))


@main.route("/busca")
def busca():
    termo = request.args.get("q", "").strip()
    noticias, reviews = [], []
    if termo:
        padrao = f"%{termo}%"
        noticias = db.session.scalars(
            db.select(Noticia)
            .where(db.or_(Noticia.titulo.ilike(padrao), Noticia.resumo.ilike(padrao),
                          Noticia.categoria.ilike(padrao)))
            .order_by(Noticia.publicado_em.desc())
        ).all()
        reviews = db.session.scalars(
            db.select(Review)
            .where(db.or_(Review.jogo.ilike(padrao), Review.titulo.ilike(padrao),
                          Review.genero.ilike(padrao)))
            .order_by(Review.publicado_em.desc())
        ).all()
        current_app.logger.info("Busca por '%s': %d notícias, %d reviews",
                                termo, len(noticias), len(reviews))
    return render_template("busca.html", termo=termo, noticias=noticias, reviews=reviews)


@main.route("/sobre")
def sobre():
    return render_template("sobre.html")


@main.route("/newsletter", methods=["POST"])
def newsletter():
    form = NewsletterForm()
    destino = destino_seguro(request.form.get("proximo"))

    if not form.validate_on_submit():
        for erros in form.errors.values():
            flash(erros[0], "danger")
        current_app.logger.warning("Newsletter: dados inválidos (%s)", form.errors)
        return redirect(destino)

    email = form.email.data.strip().lower()
    if db.session.scalar(db.select(Inscricao).filter_by(email=email)):
        flash("Este e-mail já está cadastrado na newsletter.", "info")
        current_app.logger.info("Newsletter: e-mail repetido %s", email)
    else:
        db.session.add(Inscricao(email=email))
        db.session.commit()
        flash("Cadastro feito com sucesso. Obrigado por acompanhar o SavePoint!", "success")
        current_app.logger.info("Newsletter: novo inscrito %s", email)
    return redirect(destino)
