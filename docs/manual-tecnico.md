# Manual Técnico — Potengi Digital / LinkIF

Este documento registra aspectos técnicos da implementação atual do repositório. O README apresenta o projeto; aqui o foco é a estrutura da aplicação, instalação, configuração, persistência de dados e comunicação entre as partes do sistema.

## 1. Tecnologias utilizadas

| Tecnologia | Utilização no projeto |
|---|---|
| Python | Linguagem de backend e dos comandos de manutenção. O `Dockerfile` parte de `python:3.11-slim`. |
| Django 5.2.7 | Framework web, ORM, autenticação, sessões, templates, rotas, admin e migrations. |
| HTML, CSS e JavaScript | Templates Django em `templates/`; folhas de estilo e scripts em `static/`. |
| Bootstrap 5 e Bootstrap Icons | Componentes e responsividade carregados por CDN nos templates. |
| django-crispy-forms e crispy-bootstrap5 | Renderização de formulários no padrão Bootstrap 5. |
| django-filter | Filtros de vagas e alunos. |
| django-tables2 | Tabelas usadas nas áreas administrativas e de candidaturas. |
| Pillow | Integração de campos de imagem do Django. |
| validate_docbr | Validação de CNPJ em formulários de empresa. |
| SQLite | Banco efetivamente selecionado no estado atual, pois `DEBUG=True` está fixado em `config/settings.py`. |
| PostgreSQL 15 | Serviço descrito no Compose e backend condicional nas settings para `DEBUG=False`; o código atual não chega a esse ramo. |
| Docker / Docker Compose | Construção e execução dos serviços declarados para web, banco e proxy. |
| Nginx | Proxy HTTP e entrega de `/static/` e `/media/` no Compose. |
| Gunicorn | Servidor WSGI iniciado por `entrypoint.sh`; dependência de produção. |
| python-dotenv | Dependência listada em `requirements.prod.txt`; o `settings.py` não chama `load_dotenv`. No Compose, `.env` é usado para interpolar valores do próprio Compose. |

Não há dependência de Django REST Framework ou outro framework de API REST em `requirements.txt`. A interface é predominantemente renderizada pelo Django, com alguns endpoints AJAX descritos adiante.

## 2. Estrutura do projeto

| Caminho | Responsabilidade |
|---|---|
| `config/` | Configurações, URLconf raiz e entradas WSGI/ASGI do projeto. |
| `usuarios/` | Model customizado `Usuario`, formulários e cadastro/autenticação de contas. |
| `linkif/` | Models de domínio, páginas públicas, filtros, formulários e comando `carregar_demo`. |
| `dashboard/` | Views, URLs e tabelas das áreas de aluno, empresa e coordenação; `models.py` não declara models próprios. |
| `templates/` | Layout público, páginas de autenticação, dashboards e partials reutilizados. |
| `static/` | CSS, JavaScript, SVGs, imagens e ícones estáticos versionados. |
| `media/` | Arquivos de imagem e documentos servidos como mídia. |
| `fixtures/` | Dados JSON usados pelo comando de demonstração. |
| `docs/` | Documentação estática, incluindo `index.html` do Manual do Usuário e este arquivo. |
| `nginx/nginx.conf` | Proxy para Django e aliases de arquivos estáticos e mídia. |
| `Dockerfile` | Imagem da aplicação Python/Django. |
| `docker-compose.yml` | Serviços `db`, `web`, `nginx`, rede e volumes. |
| `entrypoint.sh` | Aguarda o host `db`, aplica migrations, coleta estáticos e inicia Gunicorn. |
| `manage.py` | Interface de comandos administrativos Django. |
| `requirements.txt` | Dependências comuns Python. |
| `requirements.prod.txt` | Instala o arquivo comum e acrescenta psycopg2-binary, Gunicorn e python-dotenv. |
| `.dockerignore` | Exclui caches, ambientes virtuais, `.env`, `db.sqlite3` e padrões como `*.md` do contexto Docker. |
| `.gitignore` | Exclui caches, ambientes virtuais, banco SQLite e `.env` do Git. |

### Apps Django

- **`usuarios`**: cadastro de aluno/empresa, autenticação por e-mail e dados dos perfis.
- **`linkif`**: conteúdo público, formação, vagas, candidaturas, notícias e contatos.
- **`dashboard`**: gestão autenticada por perfil. Reutiliza models de `usuarios` e `linkif`.
- **`config`**: configuração e composição das rotas do projeto.

## 3. Instalação e execução local

### Clonagem

O endereço remoto não está definido nos arquivos do projeto. Use o endereço Git fornecido pela equipe:

```bash
git clone <URL_DO_REPOSITORIO>
cd potengi-digital
```

### Ambiente virtual

```bash
python -m venv venv
```

Ative-o de acordo com o terminal:

```bat
REM Windows CMD
venv\Scripts\activate.bat
```

```bash
source venv/bin/activate
```

Instale e inicie:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

O endereço padrão local é <http://127.0.0.1:8000/>; login em `/usuarios/login/` e Django Admin em `/admin/`.

Para uma base local vazia, dados demonstrativos podem ser importados **depois** da conta de coordenação:

```bash
python manage.py carregar_demo
```


### Fixtures de demonstração

`linkif/management/commands/carregar_demo.py` localiza `fixtures/` e chama `loaddata` nesta ordem: `cursos.json`, `competencias.json`, `areas.json`, `empresas.json`, `vagas.json`, `noticias.json`. As notícias referenciam autor de ID 1; crie primeiro a coordenação/superusuário em uma base limpa. O comando não cria esse usuário. Revise as fixtures e faça backup antes de usá-las numa base com dados importantes.


### Funcionalidades implementadas

- **Público**: home, notícias publicadas, páginas informativas, perfis de formação e vagas publicadas com filtros por título, cidade, tipo, curso e modalidade.
- **Cadastro/autenticação**: cadastro de aluno e empresa, login com e-mail, logout e rotas de recuperação/alteração de senha do Django.
- **Aluno**: painel, candidatura a vaga aprovada, lista e cancelamento de candidaturas, mensagens.
- **Empresa**: painel, cadastro/edição/exclusão de vagas próprias, consulta de candidaturas e atualização de etapas de vagas aprovadas.
- **Coordenação**: gestão de alunos/empresas, aprovação de vagas, gestão de perfis, notícias, mensagens, relatórios e configuração do site.
- **Admin Django**: disponível em `/admin/`, requer superusuário.



