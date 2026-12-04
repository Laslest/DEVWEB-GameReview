from flask_wtf import FlaskForm
from wtforms import (BooleanField, EmailField, FloatField, IntegerField, PasswordField, SelectField,
                     SelectMultipleField, StringField, SubmitField, TextAreaField, widgets)
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange, ValidationError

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


# Ilustrações disponíveis em app/static/img
IMAGENS = [
    ("arena.svg", "Arena"), ("city.svg", "Cidade"), ("controller.svg", "Controle"),
    ("fantasy.svg", "Fantasia"), ("handheld.svg", "Portátil"), ("keyboard.svg", "Teclado"),
    ("racing.svg", "Corrida"), ("retro.svg", "Retrô"),
]


class NoticiaForm(FlaskForm):
    titulo = StringField("Título", validators=[DataRequired(message="Informe o título."), Length(max=200)])
    categoria = StringField("Categoria", validators=[DataRequired(message="Informe a categoria."), Length(max=40)],
                            description="Ex.: PC, PlayStation, Xbox, Nintendo, Indies, Indústria")
    autor = StringField("Autor", validators=[DataRequired(message="Informe o autor."), Length(max=80)])
    resumo = StringField("Resumo", validators=[DataRequired(message="Escreva um resumo."), Length(max=300)])
    conteudo = TextAreaField("Conteúdo", validators=[DataRequired(message="Escreva o conteúdo.")],
                             description="Separe os parágrafos com uma linha em branco.")
    imagem = SelectField("Ilustração", choices=IMAGENS)
    leitura_min = IntegerField("Tempo de leitura (min)", default=4,
                               validators=[NumberRange(min=1, max=60, message="Entre 1 e 60 minutos.")])
    destaque = BooleanField("Mostrar nos destaques da página inicial")
    enviar = SubmitField("Salvar notícia")


class MultiCheckboxField(SelectMultipleField):
    """Lista de checkboxes (o SelectMultipleField padrão vira um <select multiple>)."""
    widget = widgets.ListWidget(prefix_label=False)
    option_widget = widgets.CheckboxInput()


class ReviewForm(FlaskForm):
    jogo = StringField("Jogo", validators=[DataRequired(message="Informe o nome do jogo."), Length(max=120)])
    titulo = StringField("Título da review", validators=[DataRequired(message="Informe o título."), Length(max=200)])
    genero = StringField("Gênero", validators=[DataRequired(message="Informe o gênero."), Length(max=40)])
    nota = FloatField("Nota (0 a 10)", validators=[
        DataRequired(message="Informe a nota."),
        NumberRange(min=0, max=10, message="A nota deve estar entre 0 e 10."),
    ])
    plataformas = MultiCheckboxField("Plataformas", choices=[
        ("pc", "PC"), ("ps5", "PS5"), ("xbox", "Xbox"), ("switch", "Switch"),
    ], validators=[DataRequired(message="Escolha pelo menos uma plataforma.")])
    autor = StringField("Autor", validators=[DataRequired(message="Informe o autor."), Length(max=80)])
    resumo = StringField("Resumo", validators=[DataRequired(message="Escreva um resumo."), Length(max=300)])
    conteudo = TextAreaField("Análise completa", validators=[DataRequired(message="Escreva a análise.")],
                             description="Separe os parágrafos com uma linha em branco.")
    imagem = SelectField("Ilustração", choices=IMAGENS)
    enviar = SubmitField("Salvar review")
