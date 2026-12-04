# SavePoint — Portal de notícias e reviews de games (Flask)

Aplicação web desenvolvida para o **Trabalho 2** da disciplina de Desenvolvimento Web.
Ela transforma o site estático do Trabalho 1 (SavePoint) em uma aplicação Flask com
banco de dados, formulários, autenticação e log.

- **Aplicação no ar:** https://laslest.pythonanywhere.com
- **Código:** https://github.com/Laslest/DEVWEB-GameReview

---

## Grupo

**Nome do grupo:** Game Reviews

| Integrante | GitHub | Divisão de tarefas na implementação |
|---|---|---|
| Davi Gesteira | [@Laslest](https://github.com/Laslest) | Estrutura inicial do projeto Flask (application factory, `run.py`, `requirements.txt`, `.gitignore`, `.env.example`); configuração com python-dotenv (`config.py`); sistema de log (`app/logging_config.py`); banco de dados com SQLAlchemy: os 5 models (`Usuario`, `Noticia`, `Review`, `Comentario`, `Inscricao`) e os comandos `init-db`, `create-admin` e `seed`; filtros Jinja2 de data; README e deploy no PythonAnywhere |
| David Pereira Ramos | [@dramos-cpu](https://github.com/dramos-cpu) | Template base (`base.html`) e herança de templates; formulários com Flask-WTF: newsletter com proteção CSRF e mensagens flash, cadastro e login de usuários com Flask-Login, comentários nas reviews e exclusão de comentários |
| Leandro Bertoldo de Oliveira | [@berthrage](https://github.com/berthrage) | Ajustes no layout base (blocos de hero, newsletter compartilhada, `extra_head` e `extra_scripts`); páginas dinâmicas com dados do banco: lista de notícias com categorias e paginação, página da notícia, lista de reviews com filtro por plataforma, página da review e página inicial |
| Carlos Victor | [@VictorSantosD](https://github.com/VictorSantosD) | Painel administrativo (`app/admin.py`): controle de acesso de administrador, formulários de notícia e review (com checkboxes de plataforma), criação, edição e exclusão de notícias e reviews |
| Cauã Raphael | [@cauaraphael](https://github.com/cauaraphael) | Busca no servidor (`/busca`); páginas de erro 403, 404 e 500 com registro no log; atualização da página Sobre e do rodapé; arquivo WSGI para o PythonAnywhere |

---

## Requisitos do trabalho

| Requisito | Onde está |
|---|---|
| Mínimo de 5 rotas | 19 rotas em `app/routes.py`, `app/auth.py` e `app/admin.py` (tabela abaixo) |
| Mínimo de 3 models | 5 models em `app/models.py`: `Usuario`, `Noticia`, `Review`, `Comentario`, `Inscricao` |
| Mínimo de 2 forms | 6 forms em `app/forms.py`: `NewsletterForm`, `RegistroForm`, `LoginForm`, `ComentarioForm`, `NoticiaForm`, `ReviewForm` |
| Log para debug | `app/logging_config.py` grava em `logs/savepoint.log` (com rotação) e no console |
| Flask, Jinja2, Flask-WTF, SQLAlchemy, dotenv | Ver `requirements.txt` |

### Rotas

| Método | URL | Função | Descrição |
|---|---|---|---|
| GET | `/` | `main.index` | Página inicial com destaques, últimas notícias, reviews e melhores notas |
| GET | `/noticias` | `main.noticias` | Lista paginada; filtro por `?categoria=PC` |
| GET | `/noticias/<slug>` | `main.noticia` | Notícia completa e notícias relacionadas |
| GET | `/reviews` | `main.reviews` | Lista de reviews; filtro por `?plataforma=pc` |
| GET/POST | `/reviews/<slug>` | `main.review` | Review completa + comentários (POST publica comentário) |
| POST | `/comentarios/<id>/excluir` | `main.excluir_comentario` | Autor ou admin exclui um comentário |
| GET | `/busca?q=` | `main.busca` | Busca em notícias e reviews |
| GET | `/sobre` | `main.sobre` | Sobre o projeto |
| POST | `/newsletter` | `main.newsletter` | Cadastro de e-mail na newsletter |
| GET/POST | `/registro` | `auth.registro` | Criar conta |
| GET/POST | `/login` | `auth.login` | Entrar |
| GET | `/logout` | `auth.logout` | Sair |
| GET | `/admin/` | `admin.painel` | Painel do administrador |
| GET/POST | `/admin/noticias/nova` | `admin.nova_noticia` | Publicar notícia |
| GET/POST | `/admin/noticias/<id>/editar` | `admin.editar_noticia` | Editar notícia |
| POST | `/admin/noticias/<id>/excluir` | `admin.excluir_noticia` | Excluir notícia |
| GET/POST | `/admin/reviews/nova` | `admin.nova_review` | Publicar review |
| GET/POST | `/admin/reviews/<id>/editar` | `admin.editar_review` | Editar review |
| POST | `/admin/reviews/<id>/excluir` | `admin.excluir_review` | Excluir review |

### Models

```
Usuario (id, nome, email, senha_hash, is_admin, criado_em)
   └── 1:N ── Comentario (id, texto, criado_em, usuario_id, review_id)
                   └── N:1 ── Review (id, jogo, titulo, slug, genero, nota, resumo,
                                      conteudo, plataformas, autor, imagem, publicado_em)
Noticia  (id, titulo, slug, categoria, resumo, conteudo, autor, imagem,
          leitura_min, destaque, publicado_em)
Inscricao (id, email, criado_em)   ← newsletter
```

---

## Organização da aplicação

```
DEVWEB-GameReview/
├── run.py                  # Ponto de entrada: cria o app (python run.py ou flask --app run ...)
├── config.py               # Classe Config: lê SECRET_KEY, DATABASE_URL, LOG_LEVEL etc. do .env
├── requirements.txt        # Dependências Python
├── .env.example            # Modelo do arquivo .env (o .env real não vai para o Git)
├── pythonanywhere_wsgi.py  # Modelo do arquivo WSGI usado no PythonAnywhere
├── app/
│   ├── __init__.py         # create_app(): junta config, log, extensões, blueprints, erros e comandos
│   ├── extensions.py       # Instâncias de SQLAlchemy, CSRFProtect e LoginManager
│   ├── models.py           # Models do banco (SQLAlchemy)
│   ├── forms.py            # Formulários (Flask-WTF / WTForms) e validações
│   ├── routes.py           # Blueprint "main": páginas públicas, busca, newsletter e comentários
│   ├── auth.py             # Blueprint "auth": cadastro, login e logout
│   ├── admin.py            # Blueprint "admin": painel e CRUD de notícias/reviews (só admin)
│   ├── errors.py           # Páginas de erro 403/404/500 com registro no log
│   ├── logging_config.py   # Configuração do log (arquivo com rotação + console)
│   ├── filters.py          # Filtros Jinja2: "Há 2 horas", datas por extenso
│   ├── commands.py         # Comandos CLI: flask init-db, flask create-admin, flask seed
│   ├── seed_data.py        # Conteúdo fictício do Trabalho 1 usado no seed
│   ├── utils.py            # slugify() para gerar URLs a partir de títulos
│   ├── static/
│   │   ├── css/style.css   # Estilo do Trabalho 1 + estilos novos (forms, painel, artigo)
│   │   ├── js/script.js    # Abrir/fechar busca, ano no rodapé, faixa "Em alta"
│   │   └── img/*.svg       # Ilustrações usadas nas notícias e reviews
│   └── templates/
│       ├── base.html           # Layout comum (navbar, flash, newsletter, rodapé) com blocos title, description, hero, content, extra_head e extra_scripts
│       ├── _flash.html         # Mensagens flash (sucesso/erro)
│       ├── _newsletter.html    # Form da newsletter (incluído em todas as páginas)
│       ├── _campo.html         # Macro que desenha um campo de form com erros
│       ├── _review_card.html   # Card de review reutilizado em várias páginas
│       ├── index.html, noticias.html, noticia.html, reviews.html, review.html,
│       ├── busca.html, sobre.html, erro.html
│       ├── auth/login.html, auth/registro.html
│       └── admin/painel.html, admin/form.html, admin/_acoes.html
├── instance/savepoint.db   # Banco SQLite (criado automaticamente, fora do Git)
└── logs/savepoint.log      # Log da aplicação (criado automaticamente, fora do Git)
```

---

## Como rodar localmente

```bash
git clone https://github.com/Laslest/DEVWEB-GameReview.git
cd DEVWEB-GameReview
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # Windows: copy .env.example .env  (depois edite a SECRET_KEY)

flask --app run init-db           # cria as tabelas
flask --app run create-admin      # cria o admin definido no .env
flask --app run seed              # carrega notícias e reviews de exemplo

flask --app run run --debug       # ou: python run.py
```

Acesse http://127.0.0.1:5000.

## Deploy no PythonAnywhere

1. Em **Consoles → Bash**: `git clone https://github.com/Laslest/DEVWEB-GameReview.git`
2. `cd DEVWEB-GameReview && mkvirtualenv savepoint --python=python3.10 && pip install -r requirements.txt`
3. `cp .env.example .env` e edite (`nano .env`) colocando uma `SECRET_KEY` nova e `LOG_LEVEL=INFO`.
4. `flask --app run init-db && flask --app run create-admin && flask --app run seed`
5. Na aba **Web**: *Add a new web app* → *Manual configuration* → mesma versão do Python.
6. Em **Virtualenv**, informe `savepoint`. Em **Static files**, adicione URL `/static/` → `/home/SEU_USUARIO/DEVWEB-GameReview/app/static`.
7. Abra o **WSGI configuration file** e cole o conteúdo de `pythonanywhere_wsgi.py` (trocando `SEU_USUARIO`).
8. Clique em **Reload**. Para atualizar depois: `git pull` no console e **Reload** de novo.

---

## Guia do usuário

### Visitante
- **Página inicial:** mostra a manchete principal, dois destaques laterais, a faixa "Em alta", as últimas notícias, as reviews mais recentes e o ranking de melhores notas. Clique em qualquer título para abrir o conteúdo completo.
- **Notícias:** lista com 6 notícias por página (use "Mais antigas →" para navegar). Filtre por categoria pela barra lateral, pelo menu **Categorias** ou clicando na categoria de uma notícia.
- **Reviews:** use os botões **Todos / PC / PS5 / Xbox / Switch** para filtrar por plataforma. Cada review tem a nota de 0 a 10, a análise completa e a seção de comentários.
- **Busca:** clique na lupa (⌕) do menu, digite um termo (nome de jogo, assunto, categoria ou gênero) e pressione Enter.
- **Newsletter:** no fim de qualquer página, digite seu e-mail e clique em **Cadastrar**. Uma mensagem confirma o cadastro (ou avisa se o e-mail é inválido ou já cadastrado).

### Leitor cadastrado
- **Criar conta:** menu **Entrar** → "Cadastre-se". Informe nome, e-mail e uma senha de pelo menos 6 caracteres.
- **Comentar:** abra uma review e escreva no campo de comentários. Você pode excluir os seus próprios comentários pelo link **Excluir**.
- **Sair:** clique no seu nome no menu → **Sair**.

### Administrador
- Entre com o e-mail e a senha definidos em `ADMIN_EMAIL` / `ADMIN_PASSWORD` no `.env`.
- No menu com o seu nome aparecem **Painel admin**, **Nova notícia** e **Nova review**.
- O **painel** mostra os totais do site, a lista de notícias e reviews (com **Editar** e **Excluir**) e os e-mails inscritos na newsletter.
- Ao criar uma notícia, marque "Mostrar nos destaques" para ela aparecer no topo da página inicial. Separe os parágrafos do conteúdo com uma linha em branco.
- O administrador também pode excluir qualquer comentário.

### Log
Todas as requisições (nível DEBUG), logins, cadastros, publicações, buscas e erros são registrados em `logs/savepoint.log`. Ajuste o nível com `LOG_LEVEL` no `.env`.