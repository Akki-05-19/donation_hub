from flask import Blueprint, request, jsonify, current_app
from backend.models.database import User
from backend.utils.auth import AuthUtils, token_required
from datetime import timedelta

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()
        
        import re
        
        email = data.get('email', '').strip()
        password = data.get('password', '')
        name = data.get('name', '').strip()
        role = data.get('role', '')
        phone = data.get('phone', '').strip().replace('-', '').replace(' ', '')
        
        # Email validation
        email_regex = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
        if not re.match(email_regex, email):
            return jsonify({'message': 'Invalid email format'}), 400
            
        # Password validation
        if len(password) < 6:
            return jsonify({'message': 'Password must be at least 6 characters'}), 400
            
        # Name validation
        if len(name) < 2:
            return jsonify({'message': 'Name must be at least 2 characters'}), 400
            
        # Phone validation (optional but if provided must be 10 digits)
        if phone and not (phone.isdigit() and len(phone) == 10):
            return jsonify({'message': 'Phone number must be 10 digits'}), 400

        # Check if user already exists
        db = current_app.config['DB']
        existing_user = User.find_by_email(db, email)
        
        if existing_user:
            return jsonify({'message': 'User already exists'}), 400
        
        # Validate role
        valid_roles = ['donor', 'org_admin', 'super_admin']
        if data['role'] not in valid_roles:
            return jsonify({'message': 'Invalid role'}), 400
        
        # Create user
        user_data = {
            'email': email,
            'password': password,
            'name': name,
            'role': data['role'],
            'phone': phone,
            'address': data.get('address', '').strip(),
            'org_id': data.get('org_id', None)  # For org_admin
        }
        
        user_id = User.create(db, user_data)
        
        return jsonify({
            'message': 'User registered successfully',
            'user_id': user_id
        }), 201
        
    except Exception as e:
        return jsonify({'message': 'Registration failed', 'error': str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.get_json()
        
        if not data.get('email') or not data.get('password'):
            return jsonify({'message': 'Email and password are required'}), 400
        
        db = current_app.config['DB']
        user = User.find_by_email(db, data['email'])
        
        if not user:
            return jsonify({'message': 'Invalid credentials'}), 401
        
        # Verify password
        if not User.verify_password(user['password'], data['password']):
            return jsonify({'message': 'Invalid credentials'}), 401
        
        # Generate token
        token = AuthUtils.generate_token(
            user['id'],
            current_app.config['JWT_SECRET_KEY'],
            timedelta(hours=24)
        )
        
        return jsonify({
            'message': 'Login successful',
            'token': token,
            'user': {
                'id': user['id'],
                'email': user['email'],
                'name': user['name'],
                'role': user['role']
            }
        }), 200
        
    except Exception as e:
        return jsonify({'message': 'Login failed', 'error': str(e)}), 500

@auth_bp.route('/profile', methods=['GET'])
@token_required
def get_profile(current_user_id):
    """Get current user profile"""
    try:
        db = current_app.config['DB']
        user = User.find_by_id(db, current_user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        # Remove password from response
        user.pop('password', None)
        user['id'] = user['id']
        
        return jsonify({'user': user}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to get profile', 'error': str(e)}), 500

@auth_bp.route('/profile', methods=['PUT'])
@token_required
def update_profile(current_user_id):
    """Update user profile"""
    try:
        data = request.get_json()
        db = current_app.config['DB']
        
        # Fields that can be updated
        allowed_fields = ['name', 'phone', 'address']
        update_data = {k: v for k, v in data.items() if k in allowed_fields}
        
        if not update_data:
            return jsonify({'message': 'No valid fields to update'}), 400
        
        User.update(db, current_user_id, update_data)
        
        return jsonify({'message': 'Profile updated successfully'}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to update profile', 'error': str(e)}), 500
