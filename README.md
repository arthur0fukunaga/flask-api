# API Flask com Flasgger

API REST desenvolvida com **Flask**, documentada com **Flasgger (Swagger)** e utilizando **PostgreSQL via Docker**.

---

## Tecnologias utilizadas

* Python 
* Flask
* Flasgger (Swagger)
* Flask-SQLAlchemy
* PostgreSQL
* Docker

---

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/arthur0fukunaga/flask-api.git
cd flask-api
```

---

### 2. Subir o banco de dados (Docker)

```bash
docker compose up -d
```

---

### 3. Criar e ativar ambiente virtual

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 4. Instalar dependências

```bash
pip install -r requirements.txt
```

---

### 5. Criar as tabelas no banco

```bash
python
```

```python
from app import create_app
from app.extensions import db

app = create_app()

with app.app_context():
    db.create_all()
```

---

### 6. Executar a aplicação

```bash
python run.py
```

---

## Acessar a documentação (Swagger)

Após rodar o projeto, acesse: http://localhost:5000/apidocs

---

## Endpoints disponíveis

### Users

* GET /users
* POST /users
* PUT /users/{id}
* DELETE /users/{id}

### Tasks

* GET /tasks
* POST /tasks
* PUT /tasks/{id}
* DELETE /tasks/{id}

### Projects

* GET /projects
* POST /projects
* PUT /projects/{id}
* DELETE /projects/{id}

### Auth

* GET /auth
* POST /login
* POST /register
* PUT /auth
* DELETE /auth

---

## Possíveis erros e soluções

### requirements.txt não encontrado

Verifique o nome correto do arquivo:

```
requirements.txt
```

---

### No module named 'flask'

Ative o ambiente virtual e instale as dependências:

```bash
venv\Scripts\activate
pip install -r requirements.txt
```

---

### Erro ao conectar no banco

Suba o Docker:

```bash
docker compose up -d
```

---

### Swagger vazio

Certifique-se de que os endpoints possuem docstrings com padrão Flasgger.

---

### Docker não inicia

Atualize o WSL:

```bash
wsl --update
wsl --shutdown
```

Reinicie o computador.

---
