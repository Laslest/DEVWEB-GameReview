from flask import Blueprint, render_template

main = Blueprint("main", __name__)


@main.route("/")
def index():
    return render_template("index.html")


@main.route("/noticias")
def noticias():
    return render_template("noticias.html")


@main.route("/reviews")
def reviews():
    return render_template("reviews.html")


@main.route("/sobre")
def sobre():
    return render_template("sobre.html")
