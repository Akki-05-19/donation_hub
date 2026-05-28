from flask import Blueprint, request, jsonify, current_app
from backend.models.database import Organization, Need
from backend.utils.auth import token_required, admin_required, super_admin_required

org_bp = Blueprint('organizations', __name__, url_prefix='/api/organizations')

@org_bp.route('/', methods=['GET'])
def get_organizations():
    """Get all verified organizations (public)"""
    try:
        db = current_app.config['DB']
        
        # Get query parameters for filtering
        org_type = request.args.get('type')
        location = request.args.get('location')
        verification_status = request.args.get('verified', 'verified')
        
        filters = {'verification_status': verification_status}
        
        if org_type:
            filters['type'] = org_type
        if location:
            filters['location'] = f"%{location}%"  # SQLite LIKE
        
        organizations = Organization.find_all(db, filters)
        
        return jsonify({'organizations': organizations}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to fetch organizations', 'error': str(e)}), 500

@org_bp.route('/needs', methods=['GET'])
def get_all_needs():
    """Get all open needs across all organizations"""
    try:
        db = current_app.config['DB']
        needs = Need.find_all(db)
        
        # Hydrate with org names
        for need in needs:
            org = Organization.find_by_id(db, need['org_id'])
            need['org_name'] = org['name'] if org else 'Unknown Organization'
            need['location'] = org['location'] if org else ''
            
        return jsonify({'needs': needs}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to fetch needs', 'error': str(e)}), 500

@org_bp.route('/<int:org_id>', methods=['GET'])
def get_organization(org_id):
    """Get organization details"""
    try:
        db = current_app.config['DB']
        organization = Organization.find_by_id(db, org_id)
        
        if not organization:
            return jsonify({'message': 'Organization not found'}), 404
        
        # Get organization needs
        needs = Need.find_by_org(db, org_id)
        
        organization['needs'] = needs
        
        return jsonify({'organization': organization}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to fetch organization', 'error': str(e)}), 500

@org_bp.route('/', methods=['POST'])
@token_required
@admin_required
def create_organization(current_user_id):
    """Create a new organization (admin only)"""
    try:
        data = request.get_json()
        db = current_app.config['DB']
        
        required_fields = ['name', 'type', 'address', 'contact_person', 'phone', 'email']
        for field in required_fields:
            if field not in data:
                return jsonify({'message': f'{field} is required'}), 400
        
        org_data = {
            'name': data['name'],
            'type': data['type'],  # orphanage, trust, hospital
            'address': data['address'],
            'location': data.get('location', ''),
            'contact_person': data['contact_person'],
            'phone': data['phone'],
            'email': data['email'],
            'website': data.get('website', ''),
            'description': data.get('description', ''),
            'mission': data.get('mission', ''),
            'photos': data.get('photos', []),
            'admin_user_id': current_user_id
        }
        
        org_id = Organization.create(db, org_data)
        
        return jsonify({
            'message': 'Organization created successfully. Pending verification.',
            'org_id': org_id
        }), 201
        
    except Exception as e:
        return jsonify({'message': 'Failed to create organization', 'error': str(e)}), 500

@org_bp.route('/<int:org_id>', methods=['PUT'])
@token_required
@admin_required
def update_organization(current_user_id, org_id):
    """Update organization"""
    try:
        data = request.get_json()
        db = current_app.config['DB']
        
        # Verify ownership or super admin
        from backend.models.database import User
        user = User.find_by_id(db, current_user_id)
        
        org = Organization.find_by_id(db, org_id)
        if not org:
            return jsonify({'message': 'Organization not found'}), 404
        
        if user['role'] != 'super_admin' and str(org.get('admin_user_id')) != current_user_id:
            return jsonify({'message': 'Unauthorized'}), 403
        
        # Fields that can be updated
        allowed_fields = ['name', 'description', 'mission', 'phone', 'email', 
                         'website', 'address', 'location', 'photos']
        update_data = {k: v for k, v in data.items() if k in allowed_fields}
        
        Organization.update(db, org_id, update_data)
        
        return jsonify({'message': 'Organization updated successfully'}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to update organization', 'error': str(e)}), 500

@org_bp.route('/<int:org_id>/verify', methods=['PUT'])
@token_required
@super_admin_required
def verify_organization(current_user_id, org_id):
    """Verify organization (super admin only)"""
    try:
        data = request.get_json()
        db = current_app.config['DB']
        
        status = data.get('status', 'verified')
        if status not in ['verified', 'rejected']:
            return jsonify({'message': 'Invalid status'}), 400
        
        Organization.update(db, org_id, {'verification_status': status})
        
        return jsonify({'message': f'Organization {status} successfully'}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to verify organization', 'error': str(e)}), 500

@org_bp.route('/<int:org_id>/needs', methods=['POST'])
@token_required
@admin_required
def add_need(current_user_id, org_id):
    """Add a need for organization"""
    try:
        data = request.get_json()
        db = current_app.config['DB']
        
        # Verify ownership
        org = Organization.find_by_id(db, org_id)
        if not org:
            return jsonify({'message': 'Organization not found'}), 404
        
        from backend.models.database import User
        user = User.find_by_id(db, current_user_id)
        
        if user['role'] != 'super_admin' and str(org.get('admin_user_id')) != current_user_id:
            return jsonify({'message': 'Unauthorized'}), 403
        
        need_data = {
            'org_id': org_id,
            'item_category': data['item_category'],  # food, clothes, medical, education
            'item_description': data['item_description'],
            'quantity_needed': data.get('quantity_needed', 0),
            'priority': data.get('priority', 'medium')
        }
        
        need_id = Need.create(db, need_data)
        
        return jsonify({
            'message': 'Need added successfully',
            'need_id': need_id
        }), 201
        
    except Exception as e:
        return jsonify({'message': 'Failed to add need', 'error': str(e)}), 500

@org_bp.route('/<int:org_id>/needs/<int:need_id>', methods=['PUT'])
@token_required
@admin_required
def update_need(current_user_id, org_id, need_id):
    """Update a need"""
    try:
        data = request.get_json()
        db = current_app.config['DB']
        
        # Verify ownership
        org = Organization.find_by_id(db, org_id)
        if not org:
            return jsonify({'message': 'Organization not found'}), 404
        
        from backend.models.database import User
        user = User.find_by_id(db, current_user_id)
        
        if user['role'] != 'super_admin' and str(org.get('admin_user_id')) != current_user_id:
            return jsonify({'message': 'Unauthorized'}), 403
        
        allowed_fields = ['item_description', 'quantity_needed', 'quantity_received', 
                         'status', 'priority']
        update_data = {k: v for k, v in data.items() if k in allowed_fields}
        
        Need.update(db, need_id, update_data)
        
        return jsonify({'message': 'Need updated successfully'}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to update need', 'error': str(e)}), 500
@org_bp.route('/alerts', methods=['POST'])
@token_required
@super_admin_required
def create_alert(current_user_id):
    """Create a new emergency alert (super admin only)"""
    try:
        data = request.get_json()
        db = current_app.config['DB']
        from backend.models.database import EmergencyAlert
        
        if not data.get('title') or not data.get('message'):
            return jsonify({'message': 'Title and message are required'}), 400
            
        alert_id = EmergencyAlert.create(db, data)
        return jsonify({'message': 'Alert created successfully', 'alert_id': alert_id}), 201
    except Exception as e:
        return jsonify({'message': 'Failed to create alert', 'error': str(e)}), 500

@org_bp.route('/alerts', methods=['GET'])
def get_alerts():
    """Get all active alerts (public)"""
    try:
        db = current_app.config['DB']
        from backend.models.database import EmergencyAlert
        alerts = EmergencyAlert.find_active(db)
        return jsonify({'alerts': alerts}), 200
    except Exception as e:
        return jsonify({'message': 'Failed to fetch alerts', 'error': str(e)}), 500
