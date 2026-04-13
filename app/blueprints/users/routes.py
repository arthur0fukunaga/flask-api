from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.user import User

users_bp = Blueprint('users', __name__)

@users_bp.route('/users', methods=['GET'])
def get_users():
    """
    Lista usuários
    ---
    tags:
      - Users
    responses:
      200:
        description: Lista de usuários
    """
    users = User.query.all()
    return jsonify([{"id": u.id, "name": u.name, "email": u.email} for u in users])

@users_bp.route('/users', methods=['POST'])
def create_user():
    """
    Cria usuário
    ---
    tags:
      - Users
    parameters:
      - in: body
        name: user
        schema:
          type: object
          properties:
            name:
              type: string
            email:
              type: string
    responses:
      201:
        description: Criado
    """
    data = request.json
    user = User(name=data['name'], email=data['email'])
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "User criado"}), 201

@users_bp.route('/users/<int:id>', methods=['PUT'])
def update_user(id):
    """
    Atualiza usuário
    ---
    tags:
      - Users
    parameters:
      - in: path
        name: id
        type: integer
    responses:
      200:
        description: Atualizado
    """
    user = User.query.get(id)
    data = request.json
    user.name = data['name']
    user.email = data['email']
    db.session.commit()
    return jsonify({"message": "Atualizado"})

@users_bp.route('/users/<int:id>', methods=['DELETE'])
def delete_user(id):
    """
    Deleta usuário
    ---
    tags:
      - Users
    parameters:
      - in: path
        name: id
        type: integer
    responses:
      204:
        description: Deletado
    """
    user = User.query.get(id)
    db.session.delete(user)
    db.session.commit()
    return '', 204