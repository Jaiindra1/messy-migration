from flask import Blueprint, jsonify, request
from models.user_model import get_all_users, get_user_by_id

user_bp = Blueprint('user', __name__)

@user_bp.route('/', methods=['GET'])
def health_check():
    return jsonify({'status': 'User Management System'}), 200

@user_bp.route('/users', methods=['GET'])
def get_users():
    users = get_all_users()
    return jsonify(users), 200

@user_bp.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = get_user_by_id(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(user), 200

