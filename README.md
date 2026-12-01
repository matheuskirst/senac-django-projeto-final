# Sistema de Controle de Estoque
Projeto final de desenvolvimento web com Django, no curso de TI do SENAC.  
[Descrição geral do projeto](DESCRIPTION.md)

## Setup
Crie um ambiente virtual python no root do projeto:
```python
py -m venv venv
```

Inicie o ambiente virtual:
```bash
venv/Scripts/activate
```

Instale os pacotes do projeto:
```python
pip install -r requirements.txt
```

## Iniciando o servidor
Para iniciar o servidor, use o comando:
```python
py manage.py runserver
```

Para criar um banco pré-populado, use o comando:
```python
py manage.py start_db
```

O comando [`start_db`](app/management/commands/start_db.py) é um script customizado que chama outros comandos definidos em [`app/management/commands`](app/management/commands/), realizando as seguintes ações:  

- Roda `py manage.py migrate` para aplicar as migrations e gerar o arquivo `db.sqlite3`;
- Cria os grupos `ADMINISTRATOR`, `MANAGER` e `OPERATOR`, aplicando suas permissões;
- Cria produtos, categorias e a quantidade em estoque;
- Cria um super usuário para testes;
- Insere usuários no banco e os adiciona aos grupos.

>[!WARNING]
>As credenciais do super usuário gerado pelo `start_db` devem ser definidas em um arquivo `.env`  
>Use [`.env.example`](.env.example) como base.
