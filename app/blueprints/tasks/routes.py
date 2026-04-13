from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.task import Task

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/tasks', methods=['GET'])
def get_tasks():
    """
    Lista tarefas
    ---
    tags:
      - Tasks
    responses:
      200:
        description: Lista de tarefas
    """
    tasks = Task.query.all()
    return jsonify([{"id": t.id, "title": t.title, "done": t.done} for t in tasks])

@tasks_bp.route('/tasks', methods=['POST'])
def create_task():
    """
    Cria tarefa
    ---
    tags:
      - Tasks
    parameters:
      - in: body
        name: task
        schema:
          type: object
          properties:
            title:
              type: string
    responses:
      201:
        description: Criado
    """
    data = request.json
    task = Task(title=data['title'])
    db.session.add(task)
    db.session.commit()
    return jsonify({"message": "Task criada"}), 201

@tasks_bp.route('/tasks/<int:id>', methods=['PUT'])
def update_task(id):
    """
    Atualiza tarefa
    ---
    tags:
      - Tasks
    parameters:
      - in: path
        name: id
        type: integer
    responses:
      200:
        description: Atualizado
    """
    task = Task.query.get(id)
    data = request.json
    task.title = data['title']
    task.done = data.get('done', False)
    db.session.commit()
    return jsonify({"message": "Atualizado"})

@tasks_bp.route('/tasks/<int:id>', methods=['DELETE'])
def delete_task(id):
    """
    Deleta tarefa
    ---
    tags:
      - Tasks
    parameters:
      - in: path
        name: id
        type: integer
    responses:
      204:
        description: Deletado
    """
    task = Task.query.get(id)
    db.session.delete(task)
    db.session.commit()
    return '', 204