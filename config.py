import os

from dotenv import load_dotenv

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Lê as variáveis do arquivo .env (se existir) para o ambiente.
load_dotenv(os.path.join(BASE_DIR, ".env"))


class Config:
    """Configurações da aplicação, lidas do ambiente/.env."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "chave-de-desenvolvimento")

    # SQLite relativo é criado dentro da pasta instance/ pelo Flask-SQLAlchemy.
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///savepoint.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()
    LOG_DIR = os.path.join(BASE_DIR, "logs")

    ADMIN_EMAIL = os.environ.get("ADMIN_EMAIL", "admin@savepoint.com")
    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")

    ITENS_POR_PAGINA = 6
