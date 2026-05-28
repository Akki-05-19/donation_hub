from flask import Blueprint, request, jsonify, current_app
from backend.models.database import Orphan, AdoptionInquiry, Organization
from backend.utils.auth import token_required, admin_required, super_admin_required

orphan_bp = Blueprint('orphans', __name__, url_prefix='/api/orphans')
adoption_bp = Blueprint('adoption', __name__, url_prefix='/api/adoption')

# ==================== ORPHAN ROUTES ====================

@orphan_bp.route('/', methods=['GET'])
def get_orphans_public():
    """Get all available orphans (anonymized for public view)"""
    try:
        db = current_app.config['DB']
        
        # Get query parameters for filtering
        gender = request.args.get('gender')
        age_group = request.args.get('age_group')
        
        filters = {}
        if gender:
            filters['gender'] = gender
        if age_group:
            filters['age_group'] = age_group
        
        orphans = Orphan.find_all_public(db, filters)
        
        return jsonify({'orphans': orphans}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to fetch orphans', 'error': str(e)}), 500

@orphan_bp.route('/<int:orphan_id>', methods=['GET'])
def get_orphan_public(orphan_id):
    """Get single orphan details (anonymized for public)"""
    try:
        db = current_app.config['DB']
        orphan = Orphan.find_by_id(db, orphan_id, full_data=False)
        
        if not orphan:
            return jsonify({'message': 'Orphan not found'}), 404
        
        return jsonify({'orphan': orphan}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to fetch orphan', 'error': str(e)}), 500

@orphan_bp.route('/', methods=['POST'])
@token_required
@admin_required
def create_orphan(current_user_id):
    """Create orphan profile (org admin only)"""
    try:
        data = request.get_json()
        db = current_app.config['DB']
        
        # Validate required fields
        required_fields = ['org_id', 'gender', 'age_group', 'brief_description', 'health_status']
        for field in required_fields:
            if field not in data:
                return jsonify({'message': f'{field} is required'}), 400
        
        # Verify organization ownership
        from backend.models.database import User
        user = User.find_by_id(db, current_user_id)
        
        org = Organization.find_by_id(db, data['org_id'])
        if not org:
            return jsonify({'message': 'Organization not found'}), 404
        
        if user['role'] != 'super_admin' and str(org.get('admin_user_id')) != current_user_id:
            return jsonify({'message': 'Unauthorized'}), 403
        
        orphan_data = {
            'org_id': data['org_id'],
            'gender': data['gender'],
            'age_group': data['age_group'],  # infant, toddler, child
            'brief_description': data['brief_description'],
            'health_status': data['health_status'],
            # Sensitive fields (only for authorized access)
            'full_name': data.get('full_name', ''),
            'date_of_birth': data.get('date_of_birth', ''),
            'medical_history': data.get('medical_history', ''),
            'background': data.get('background', ''),
            'legal_documents': data.get('legal_documents', [])
        }
        
        orphan_id = Orphan.create(db, orphan_data)
        
        return jsonify({
            'message': 'Orphan profile created successfully',
            'orphan_id': orphan_id
        }), 201
        
    except Exception as e:
        return jsonify({'message': 'Failed to create orphan profile', 'error': str(e)}), 500

@orphan_bp.route('/<int:orphan_id>/full', methods=['GET'])
@token_required
@admin_required
def get_orphan_full(current_user_id, orphan_id):
    """Get full orphan details (authorized personnel only)"""
    try:
        db = current_app.config['DB']
        from backend.models.database import User
        
        user = User.find_by_id(db, current_user_id)
        orphan = Orphan.find_by_id(db, orphan_id, full_data=True)
        
        if not orphan:
            return jsonify({'message': 'Orphan not found'}), 404
        
        # Check authorization
        if user['role'] != 'super_admin':
            org = Organization.find_by_id(db, orphan['org_id'])
            if not org or str(org.get('admin_user_id')) != current_user_id:
                return jsonify({'message': 'Unauthorized'}), 403
        
        return jsonify({'orphan': orphan}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to fetch orphan details', 'error': str(e)}), 500

@orphan_bp.route('/<int:orphan_id>', methods=['PUT'])
@token_required
@admin_required
def update_orphan(current_user_id, orphan_id):
    """Update orphan profile"""
    try:
        data = request.get_json()
        db = current_app.config['DB']
        from backend.models.database import User
        
        user = User.find_by_id(db, current_user_id)
        orphan = Orphan.find_by_id(db, orphan_id, full_data=True)
        
        if not orphan:
            return jsonify({'message': 'Orphan not found'}), 404
        
        # Check authorization
        if user['role'] != 'super_admin':
            org = Organization.find_by_id(db, orphan['org_id'])
            if not org or str(org.get('admin_user_id')) != current_user_id:
                return jsonify({'message': 'Unauthorized'}), 403
        
        # Fields that can be updated
        allowed_fields = ['gender', 'age_group', 'brief_description', 'health_status',
                         'full_name', 'date_of_birth', 'medical_history', 'background',
                         'adoption_status', 'legal_documents']
        
        update_data = {k: v for k, v in data.items() if k in allowed_fields}
        
        if not update_data:
            return jsonify({'message': 'No valid fields to update'}), 400
        
        Orphan.update(db, orphan_id, update_data)
        
        return jsonify({'message': 'Orphan profile updated successfully'}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to update orphan profile', 'error': str(e)}), 500

# ==================== ADOPTION INQUIRY ROUTES ====================

@adoption_bp.route('/inquiries', methods=['POST'])
@token_required
def create_inquiry(current_user_id):
    """Create adoption inquiry"""
    try:
        data = request.get_json()
        db = current_app.config['DB']
        
        # Validate required fields
        orphan_id = data.get('orphan_id')
        if not orphan_id:
            return jsonify({'message': 'Orphan ID is required'}), 400
            
        reason = data.get('reason_for_adoption', '').strip()
        if not reason or len(reason) < 20:
            return jsonify({'message': 'Reason for adoption must be at least 20 characters'}), 400
            
        marital_status = data.get('marital_status', '')
        occupation = data.get('occupation', '').strip()
        income_range = data.get('income_range', '')
        home_type = data.get('home_type', '')
        
        if not marital_status or not occupation or not income_range or not home_type:
            return jsonify({'message': 'All details are required for adoption inquiry'}), 400

        # Verify orphan exists and is available
        orphan = Orphan.find_by_id(db, orphan_id, full_data=False)
        if not orphan:
            return jsonify({'message': 'Orphan not found'}), 404
        
        inquiry_data = {
            'potential_adopter_id': current_user_id,
            'orphan_id': orphan_id,
            'message': data.get('message', '').strip(),
            'adopter_info': {
                'marital_status': marital_status,
                'occupation': occupation,
                'income_range': income_range,
                'home_type': home_type,
                'other_children': int(data.get('other_children', 0)),
                'reason_for_adoption': reason
            }
        }
        
        inquiry_id = AdoptionInquiry.create(db, inquiry_data)
        
        return jsonify({
            'message': 'Adoption inquiry submitted successfully. You will be contacted shortly.',
            'inquiry_id': inquiry_id
        }), 201
        
    except Exception as e:
        return jsonify({'message': 'Failed to create inquiry', 'error': str(e)}), 500

@adoption_bp.route('/inquiries', methods=['GET'])
@token_required
def get_inquiries(current_user_id):
    """Get adoption inquiries"""
    try:
        db = current_app.config['DB']
        from backend.models.database import User
        
        user = User.find_by_id(db, current_user_id)
        
        all_inquiries = AdoptionInquiry.find_all(db)
        inquiries = []
        
        if user['role'] == 'super_admin':
            # Super admin sees all inquiries
            inquiries = all_inquiries
        elif user['role'] == 'org_admin':
            # Org admin sees inquiries for their orphans
            org_id = user.get('org_id')
            if org_id:
                # Get all orphans from this organization
                orphans = Orphan.find_all_public(db, {'org_id': org_id})
                orphan_ids = [o['id'] for o in orphans]
                
                # Filter inquiries for these orphans
                inquiries = [i for i in all_inquiries if i['orphan_id'] in orphan_ids]
        else:
            # Users see their own inquiries
            # Note: current_user_id is string, potential_adopter_id in DB might be int or string depending on insertion
            # But in create_inquiry we passed current_user_id which is string.
            # Let's ensure robust comparison if needed, but string match should work if consistency is maintained.
            inquiries = [i for i in all_inquiries if str(i['potential_adopter_id']) == current_user_id]
        
        return jsonify({'inquiries': inquiries}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to fetch inquiries', 'error': str(e)}), 500

@adoption_bp.route('/inquiries/<int:inquiry_id>/status', methods=['PUT'])
@token_required
@admin_required
def update_inquiry_status(current_user_id, inquiry_id):
    """Update adoption inquiry status (admin only)"""
    try:
        data = request.get_json()
        db = current_app.config['DB']
        
        if not data.get('status'):
            return jsonify({'message': 'Status is required'}), 400
        
        valid_statuses = ['pending', 'reviewed', 'approved', 'rejected', 'completed']
        if data['status'] not in valid_statuses:
            return jsonify({'message': 'Invalid status'}), 400
        
        notes = data.get('notes', '')
        
        AdoptionInquiry.update_status(db, inquiry_id, data['status'], notes)
        
        return jsonify({'message': 'Inquiry status updated successfully'}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to update inquiry status', 'error': str(e)}), 500

@adoption_bp.route('/process-guide', methods=['GET'])
def get_adoption_guide():
    """Get adoption process guide"""
    guide = {
        'title': 'Adoption Process Guide',
        'steps': [
            {
                'step': 1,
                'title': 'Submit Inquiry',
                'description': 'Fill out the adoption inquiry form with your details and preferences.'
            },
            {
                'step': 2,
                'title': 'Initial Review',
                'description': 'Our team will review your application and verify your information.'
            },
            {
                'step': 3,
                'title': 'Home Study',
                'description': 'A social worker will conduct a home study to assess your readiness.'
            },
            {
                'step': 4,
                'title': 'Matching',
                'description': 'We will work to match you with a suitable child based on various factors.'
            },
            {
                'step': 5,
                'title': 'Meeting & Bonding',
                'description': 'You will meet the child and spend time together to build a relationship.'
            },
            {
                'step': 6,
                'title': 'Legal Process',
                'description': 'Complete all legal requirements and court proceedings for adoption.'
            },
            {
                'step': 7,
                'title': 'Finalization',
                'description': 'Receive final adoption decree and bring your child home.'
            }
        ],
        'eligibility': [
            'Must be at least 25 years old',
            'Financially stable with steady income',
            'Clean criminal background check',
            'Completion of adoption education program',
            'Physical and mental health evaluation'
        ],
        'required_documents': [
            'Government-issued ID',
            'Proof of income and employment',
            'Medical certificates',
            'Police clearance certificate',
            'Marriage certificate (if applicable)',
            'Home ownership or rental agreement',
            'Character reference letters'
        ]
    }
    
    return jsonify({'guide': guide}), 200
