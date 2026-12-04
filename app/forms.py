from flask_wtf import FlaskForm
from wtforms import EmailField, SubmitField
from wtforms.validators import DataRequired, Email, Length


class NewsletterForm(FlaskForm):
    email = EmailField("E-mail", validators=[
        DataRequired(message="Informe seu e-mail."),
        Email(message="Digite um e-mail válido."),
        Length(max=120),
    ])
    enviar = SubmitField("Cadastrar")
