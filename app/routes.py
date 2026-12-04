from flask import Blueprint, current_app, render_template, request

from .extensions import db
from .models import Noticia, Review

main = Blueprint("main", __name__)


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


@main.route("/reviews/<slug>")
def review(slug):
    item = db.first_or_404(db.select(Review).filter_by(slug=slug))
    return render_template("review.html", review=item)


@main.route("/sobre")
def sobre():
    return render_template("sobre.html")
