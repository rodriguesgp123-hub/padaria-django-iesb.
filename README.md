# Padaria Pão Quentinho — Django
Projeto acadêmico de catálogo e pedidos online de uma padaria, desenvolvido com Django e Python.

## Funcionalidades
- Catálogo de produtos disponíveis com descrição e preço.
- Envio de pedido com nome, telefone, endereço e quantidade.
- Persistência de produtos e pedidos no banco SQLite.
- Administração de produtos e pedidos pelo Django Admin.

## Executar localmente
Requisitos: Python 3.10+.

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Acesse http://127.0.0.1:8000/ para o catálogo e http://127.0.0.1:8000/admin/ para o painel. Cadastre produtos pelo admin para exibi-los na página inicial.

## Estrutura
- `padaria/`: configurações e rotas do projeto.
- `loja/`: models, views e administração.
- `templates/loja/`: interface HTML.

## Nota de segurança
A configuração incluída é somente para desenvolvimento local (DEBUG ligado, chave de exemplo e SQLite). Antes de hospedar, configure SECRET_KEY em variável de ambiente, DEBUG=False, ALLOWED_HOSTS, banco de produção e arquivos estáticos. Não publique dados pessoais reais de clientes.