"""
Modelo do arquivo WSGI para o PythonAnywhere.

No PythonAnywhere, abra a aba "Web" > "WSGI configuration file" e substitua
o conteúdo do arquivo por este, trocando SEU_USUARIO pelo seu usuário.
"""
import sys

CAMINHO_PROJETO = "/home/SEU_USUARIO/DEVWEB-GameReview"
if CAMINHO_PROJETO not in sys.path:
    sys.path.insert(0, CAMINHO_PROJETO)

# O config.py já carrega o .env que está na pasta do projeto.
from run import app as application  # noqa: E402,F401
