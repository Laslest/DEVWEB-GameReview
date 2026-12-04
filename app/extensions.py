from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect

# As extensões são criadas aqui (sem app) e ligadas à aplicação em create_app().
db = SQLAlchemy()
csrf = CSRFProtect()
