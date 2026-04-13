from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.project import Project

projects_bp = Blueprint('projects', __name__)

@projects_bp.route('/projects', methods=['GET'])
def get_projects():
    """
    Lista projetos
    ---
    tags:
      - Projects
    responses:
      200:
        description: Lista de projetos
    """
    projects = Project.query.all()
    return jsonify([{"id": p.id, "name": p.name} for p in projects])

@projects_bp.route('/projects', methods=['POST'])
def create_project():
    """
    Cria projeto
    ---
    tags:
      - Projects
    parameters:
      - in: body
        name: project
        schema:
          type: object
          properties:
            name:
              type: string
    responses:
      201:
        description: Criado
    """
    data = request.json
    project = Project(name=data['name'])
    db.session.add(project)
    db.session.commit()
    return jsonify({"message": "Projeto criado"}), 201

@projects_bp.route('/projects/<int:id>', methods=['PUT'])
def update_project(id):
    """
    Atualiza projeto
    ---
    tags:
      - Projects
    parameters:
      - in: path
        name: id
        type: integer
    responses:
      200:
        description: Atualizado
    """
    project = Project.query.get(id)
    data = request.json
    project.name = data['name']
    db.session.commit()
    return jsonify({"message": "Atualizado"})

@projects_bp.route('/projects/<int:id>', methods=['DELETE'])
def delete_project(id):
    """
    Deleta projeto
    ---
    tags:
      - Projects
    parameters:
      - in: path
        name: id
        type: integer
    responses:
      204:
        description: Deletado
    """
    project = Project.query.get(id)
    db.session.delete(project)
    db.session.commit()
    return '', 204