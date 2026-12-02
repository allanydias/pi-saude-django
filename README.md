# PI Saúde - Tela "Escolher Profissional" (Django)

Projeto Integrador SENAC: plataforma de agendamento e pré-triagem em saúde.
Este repositório contém a tela **Escolher Profissional**, desenvolvida em Django por **Allany Dias de Oliveira**.

## Sobre o projeto

A tela permite ao paciente visualizar os profissionais de saúde disponíveis, com foto, nome, especialidade, CRM, distância e hospital, e iniciar o agendamento de uma consulta.

Os dados vêm do banco de dados (SQLite), não de valores fixos no código. Eles são cadastrados e editados pelo Django Admin, e a tela os exibe ordenados pela distância.

## Funcionalidades

- Listagem de profissionais vinda do banco de dados
- Cadastro de hospitais e profissionais pelo Django Admin
- Upload e exibição da foto do profissional
- Ordenação automática por distância (menor primeiro)
- Card reutilizável com `{% include %}`
- Mensagem quando não há profissionais cadastrados

## Tecnologias

- Python 3
- Django 6.1
- SQLite
- Pillow (imagens)
- HTML e CSS

## Como o banco é usado

| Model | Campos |
|---|---|
| `Hospital` | nome, endereço |
| `Profissional` | nome, especialidade, CRM, foto, distância (km), hospital |

`Profissional` se relaciona com `Hospital` por **ForeignKey** (um hospital tem vários profissionais). A view consulta o banco com `select_related('hospital')`, evitando uma consulta extra por card, e envia os dados ao template.

## Estrutura de pastas

```text
django/
├── agendamento/
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   ├── static/agendamento/
│   │   └── style.css
│   ├── templates/agendamento/
│   │   ├── _cartao_profissional.html
│   │   └── escolher_profissional.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── media/profissionais/
│   ├── foto_medica1.png
│   └── foto_medica2.png
├── projeto/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

### Papel de cada parte

- `agendamento/models.py`: models `Hospital` e `Profissional`
- `agendamento/admin.py`: registro dos models no Django Admin
- `agendamento/views.py`: view `escolher_profissional`, que consulta o banco
- `agendamento/urls.py`: rotas do app
- `agendamento/templates/`: página e card do profissional
- `agendamento/static/`: CSS da tela
- `media/profissionais/`: fotos enviadas
- `projeto/`: configurações e rotas principais

## Rotas

| Rota | Descrição |
|---|---|
| `/` | Redireciona para a tela de profissionais |
| `/profissionais/` | Tela Escolher Profissional |
| `/admin/` | Django Admin (cadastro dos dados) |

## Como executar

```bash
git clone https://github.com/allanydias/pi-saude-django.git
cd pi-saude-django

python -m venv venv
source venv/Scripts/activate      # Git Bash (Windows)
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

1. Acesse `http://127.0.0.1:8000/admin` e cadastre hospitais e profissionais.
2. Acesse `http://127.0.0.1:8000/profissionais/` para ver a tela.

## Evidências

Capturas de tela da tela em execução e do Django Admin (lista de Hospitais e Profissionais), além da demonstração antes e depois de alterar a distância de um profissional, estão anexadas na entrega.
