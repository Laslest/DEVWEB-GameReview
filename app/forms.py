from flask_wtf import FlaskForm
from wtforms import BooleanField, EmailField, PasswordField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError

from .extensions import db
from .models import Usuario


class NewsletterForm(FlaskForm):
    email = EmailField("E-mail", validators=[
        DataRequired(message="Informe seu e-mail."),
        Email(message="Digite um e-mail válido."),
        Length(max=120),
    ])
    enviar = SubmitField("Cadastrar")


class RegistroForm(FlaskForm):
    nome = StringField("Nome", validators=[
        DataRequired(message="Informe seu nome."),
        Length(min=2, max=80, message="O nome deve ter entre 2 e 80 caracteres."),
    ])
    email = EmailField("E-mail", validators=[
        DataRequired(message="Informe seu e-mail."),
        Email(message="Digite um e-mail válido."),
        Length(max=120),
    ])
    senha = PasswordField("Senha", validators=[
        DataRequired(message="Crie uma senha."),
        Length(min=6, message="A senha deve ter pelo menos 6 caracteres."),
    ])
    confirmar = PasswordField("Confirmar senha", validators=[
        DataRequired(message="Repita a senha."),
        EqualTo("senha", message="As senhas não conferem."),
    ])
    enviar = SubmitField("Criar conta")

    def validate_email(self, campo):
        email = campo.data.strip().lower()
        if db.session.scalar(db.select(Usuario).filter_by(email=email)):
            raise ValidationError("Já existe uma conta com este e-mail.")


class LoginForm(FlaskForm):
    email = EmailField("E-mail", validators=[
        DataRequired(message="Informe seu e-mail."),
        Email(message="Digite um e-mail válido."),
    ])
    senha = PasswordField("Senha", validators=[DataRequired(message="Informe sua senha.")])
    lembrar = BooleanField("Manter conectado")
    enviar = SubmitField("Entrar")


class ComentarioForm(FlaskForm):
    texto = TextAreaField("Seu comentário", validators=[
        DataRequired(message="Escreva algo antes de enviar."),
        Length(min=3, max=1000, message="O comentário deve ter entre 3 e 1000 caracteres."),
    ])
    enviar = SubmitField("Publicar comentário")
