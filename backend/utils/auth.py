import jwt
from datetime import datetime, timedelta
from functools import wraps
from flask import request, jsonify


class AuthUtils:
    """Authentication utility functions"""
    
    @staticmethod
    def generate_token(user_id, secret_key, expires_delta=None):
        """Generate JWT token"""
        if expires_delta is None:
            expires_delta = timedelta(hours=1)
        
        payload = {
            'user_id': str(user_id),
            'exp': datetime.utcnow() + expires_delta,
            'iat': datetime.utcnow()
        }
        
        return jwt.encode(payload, secret_key, algorithm='HS256')
    
    @staticmethod
    def decode_token(token, secret_key):
        """Decode JWT token"""
        try:
            payload = jwt.decode(token, secret_key, algorithms=['HS256'])
            return payload
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None

def token_required(f):
    """Decorator to require valid JWT token"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        # Get token from header
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]
            except IndexError:
                return jsonify({'message': 'Invalid token format'}), 401
        
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
        
        try:
            from flask import current_app
            payload = AuthUtils.decode_token(token, current_app.config['JWT_SECRET_KEY'])
            
            if payload is None:
                return jsonify({'message': 'Token is invalid or expired'}), 401
            
            current_user_id = payload['user_id']
            
        except Exception as e:
            return jsonify({'message': 'Token validation failed', 'error': str(e)}), 401
        
        return f(current_user_id, *args, **kwargs)
    
    return decorated

def admin_required(f):
    """Decorator to require admin role"""
    @wraps(f)
    def decorated(current_user_id, *args, **kwargs):
        from flask import current_app
        from backend.models.database import User
        
        db = current_app.config['DB']
        user = User.find_by_id(db, current_user_id)
        
        if not user or user.get('role') not in ['super_admin', 'org_admin']:
            return jsonify({'message': 'Admin access required'}), 403
        
        return f(current_user_id, *args, **kwargs)
    
    return decorated

def super_admin_required(f):
    """Decorator to require super admin role"""
    @wraps(f)
    def decorated(current_user_id, *args, **kwargs):
        from flask import current_app
        from backend.models.database import User
        
        db = current_app.config['DB']
        user = User.find_by_id(db, current_user_id)
        
        if not user or user.get('role') != 'super_admin':
            return jsonify({'message': 'Super admin access required'}), 403
        
        return f(current_user_id, *args, **kwargs)
    
    return decorated
