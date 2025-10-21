from flask import Blueprint, jsonify, request
from models import User
from flask_jwt_extended import create_access_token, create_refresh_token

auth_bp = Blueprint('auth', __name__)

@auth_bp.post('/signup')
def register_user():
    data = request.get_json()
    user = User.get_user_by_username(username=data.get('username'))
    if user is not None:
        return jsonify({"message": "User already exists"}), 400
    
    new_user = User(
        username=data.get('username'),
        email=data.get('email')
    )
    new_user.set_password(password=data.get('password'))
    new_user.save() 
    return jsonify({"message": "User created"}), 201


@auth_bp.post('/login')
def login():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Missing JSON data'}), 400

    username = data.get('username')
    password = data.get('password')

    user = User.query.filter_by(username=username).first()

    if user and user.check_password(password):
        access_token = create_access_token(identity=user.username)
        refresh_token = create_refresh_token(identity=user.username)

        return jsonify({
            'message': 'Login successful',
            'user': user.username,
            'tokens': {
                'access': access_token,
                'refresh': refresh_token
            }
        }), 200

    else:
        return jsonify({'error': 'Invalid credentials'}), 401