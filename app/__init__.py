from flask import Flask
from flasgger import Swagger
from .extensions import db

from .blueprints.users.routes import users_bp
from .blueprints.tasks.routes import tasks_bp
from .blueprints.projects.routes import projects_bp
from .blueprints.auth.routes import auth_bp


def create_app():
    app = Flask(__name__)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://user:password@localhost:5432/flaskdb'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    Swagger(app)

    app.register_blueprint(users_bp)
    app.register_blueprint(tasks_bp)
    app.register_blueprint(projects_bp)
    app.register_blueprint(auth_bp)

    return app