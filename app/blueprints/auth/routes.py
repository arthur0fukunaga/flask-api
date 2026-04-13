from flask import Blueprint, jsonify

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Login
    ---
    tags:
      - Auth
    responses:
      200:
        description: Login OK
    """
    return jsonify({"message": "Login fake"})

@auth_bp.route('/register', methods=['POST'])
def register():
    """
    Registro
    ---
    tags:
      - Auth
    responses:
      201:
        description: Registrado
    """
    return jsonify({"message": "Register fake"}), 201

@auth_bp.route('/auth', methods=['GET'])
def auth_get():
    """
    GET auth
    ---
    tags:
      - Auth
    responses:
      200:
        description: OK
    """
    return jsonify({"message": "Auth GET"})

@auth_bp.route('/auth', methods=['PUT'])
def auth_put():
    """
    PUT auth
    ---
    tags:
      - Auth
    responses:
      200:
        description: OK
    """
    return jsonify({"message": "Auth PUT"})

@auth_bp.route('/auth', methods=['DELETE'])
def auth_delete():
    """
    DELETE auth
    ---
    tags:
      - Auth
    responses:
      204:
        description: Deletado
    """
    return '', 204