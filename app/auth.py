from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from .extensions import db
from .forms import LoginForm, RegistroForm
from .models import Usuario
from .routes import destino_seguro

auth = Blueprint("auth", __name__)


@auth.route("/registro", methods=["GET", "POST"])
def registro():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    form = RegistroForm()
    if form.validate_on_submit():
        usuario = Usuario(nome=form.nome.data.strip(), email=form.email.data.strip().lower())
        usuario.set_senha(form.senha.data)
        db.session.add(usuario)
        db.session.commit()
        login_user(usuario)
        current_app.logger.info("Novo usuário cadastrado: %s (id=%s)", usuario.email, usuario.id)
        flash(f"Bem-vindo(a), {usuario.nome}! Sua conta foi criada.", "success")
        return redirect(url_for("main.index"))

    if form.errors:
        current_app.logger.debug("Registro com erros de validação: %s", form.errors)
    return render_template("auth/registro.html", form=form)


@auth.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data.strip().lower()
        usuario = db.session.scalar(db.select(Usuario).filter_by(email=email))
        if usuario and usuario.verifica_senha(form.senha.data):
            login_user(usuario, remember=form.lembrar.data)
            current_app.logger.info("Login realizado: %s", email)
            flash(f"Olá, {usuario.nome}!", "success")
            return redirect(destino_seguro(request.args.get("next")))
        current_app.logger.warning("Tentativa de login inválida para %s", email)
        flash("E-mail ou senha incorretos.", "danger")

    return render_template("auth/login.html", form=form)


@auth.route("/logout")
@login_required
def logout():
    current_app.logger.info("Logout: %s", current_user.email)
    logout_user()
    flash("Você saiu da sua conta.", "info")
    return redirect(url_for("main.index"))
