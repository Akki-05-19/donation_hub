from flask import Blueprint, request, jsonify, current_app
from backend.models.database import Donation, Organization
from backend.utils.auth import token_required
from datetime import datetime

donation_bp = Blueprint('donations', __name__, url_prefix='/api/donations')

@donation_bp.route('/', methods=['POST'])
@token_required
def create_donation(current_user_id):
    """Create a new donation"""
    try:
        data = request.get_json()
        db = current_app.config['DB']
        
        # Validate required fields
        org_id = data.get('org_id')
        donation_type = data.get('type')
        phone = data.get('phone', '').strip().replace('-', '').replace(' ', '')
        
        if not org_id:
            return jsonify({'message': 'Organization ID is required'}), 400
        
        if not donation_type:
            return jsonify({'message': 'Donation type is required'}), 400

        # Validate phone
        if phone and not (phone.isdigit() and len(phone) == 10):
            return jsonify({'message': 'Please provide a valid 10-digit phone number'}), 400
        
        # Verify organization exists
        org = Organization.find_by_id(db, org_id)
        if not org:
            return jsonify({'message': 'Organization not found'}), 404
        
        donation_data = {
            'donor_id': current_user_id,
            'org_id': org_id,
            'donation_type': donation_type,  # monetary, food, clothes, medical, education
            'date': datetime.utcnow(),
            'phone': phone or ''
        }
        
        # Handle different donation types
        if donation_type == 'monetary':
            amount = data.get('amount')
            if not amount:
                return jsonify({'message': 'Amount is required for monetary donation'}), 400
            
            try:
                amount_val = float(amount)
                if amount_val <= 0:
                    raise ValueError
            except ValueError:
                return jsonify({'message': 'Please enter a valid amount greater than 0'}), 400
                
            donation_data['amount'] = amount_val
            donation_data['currency'] = data.get('currency', 'USD')
            donation_data['payment_method'] = data.get('payment_method', 'card')
            donation_data['transaction_id'] = data.get('transaction_id', '')
            donation_data['recurring'] = data.get('recurring', False)
            
        else:  # In-kind donation
            description = data.get('item_description', '').strip()
            if not description or len(description) < 5:
                return jsonify({'message': 'Item description must be at least 5 characters'}), 400
            
            quantity = data.get('quantity')
            try:
                quantity_val = int(quantity) if quantity else 1
                if quantity_val <= 0:
                    raise ValueError
            except ValueError:
                return jsonify({'message': 'Quantity must be a positive number'}), 400

            donation_data['item_description'] = description
            donation_data['quantity'] = quantity_val
            donation_data['delivery_method'] = data.get('delivery_method', 'pickup')
        
        donation_data['notes'] = data.get('notes', '')
        donation_data['anonymous'] = data.get('anonymous', False)
        
        donation_id = Donation.create(db, donation_data)
        
        return jsonify({
            'message': 'Donation created successfully',
            'donation_id': donation_id
        }), 201
        
    except Exception as e:
        return jsonify({'message': 'Failed to create donation', 'error': str(e)}), 500

@donation_bp.route('/', methods=['GET'])
@token_required
def get_donations(current_user_id):
    """Get donations for current user"""
    try:
        db = current_app.config['DB']
        from backend.models.database import User
        
        user = User.find_by_id(db, current_user_id)
        
        if user['role'] == 'super_admin':
            # Super admin can see all donations
            donations = Donation.find_all(db)
        elif user['role'] == 'org_admin':
            # Org admin can see donations to their organization
            org_id = user.get('org_id')
            if org_id:
                donations = Donation.find_all(db, {'org_id': org_id})
            else:
                donations = []
        else:
            # Donors can see their own donations
            donations = Donation.find_all(db, {'donor_id': current_user_id})
        
        return jsonify({'donations': donations}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to fetch donations', 'error': str(e)}), 500

@donation_bp.route('/<int:donation_id>', methods=['GET'])
@token_required
def get_donation(current_user_id, donation_id):
    """Get single donation details"""
    try:
        db = current_app.config['DB']
        
        donation = Donation.find_by_id(db, donation_id)
        
        if not donation:
            return jsonify({'message': 'Donation not found'}), 404
        
        # Check authorization
        from backend.models.database import User
        user = User.find_by_id(db, current_user_id)
        
        if (user['role'] != 'super_admin' and 
            str(donation['donor_id']) != current_user_id and
            user.get('org_id') != donation['org_id']):
            return jsonify({'message': 'Unauthorized'}), 403
        
        donation['_id'] = str(donation['_id'])
        donation['donor_id'] = str(donation['donor_id'])
        
        return jsonify({'donation': donation}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to fetch donation', 'error': str(e)}), 500

@donation_bp.route('/<int:donation_id>/status', methods=['PUT'])
@token_required
def update_donation_status(current_user_id, donation_id):
    """Update donation status"""
    try:
        data = request.get_json()
        db = current_app.config['DB']
        
        if not data.get('status'):
            return jsonify({'message': 'Status is required'}), 400
        
        valid_statuses = ['pending', 'completed', 'failed', 'refunded']
        if data['status'] not in valid_statuses:
            return jsonify({'message': 'Invalid status'}), 400
        
        # Check authorization
        from backend.models.database import User
        user = User.find_by_id(db, current_user_id)
        
        if user['role'] not in ['super_admin', 'org_admin']:
            return jsonify({'message': 'Unauthorized'}), 403
        
        Donation.update_status(db, donation_id, data['status'])
        
        return jsonify({'message': 'Donation status updated successfully'}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to update donation status', 'error': str(e)}), 500

@donation_bp.route('/stats', methods=['GET'])
@token_required
def get_donation_stats(current_user_id):
    """Get donation statistics"""
    try:
        db = current_app.config['DB']
        from backend.models.database import User
        
        user = User.find_by_id(db, current_user_id)
        
        # Build filter based on role
        filters = {}
        if user['role'] == 'org_admin' and user.get('org_id'):
            filters['org_id'] = user['org_id']
        elif user['role'] == 'donor':
            filters['donor_id'] = current_user_id
        
        donations = Donation.find_all(db, filters)
        
        # Calculate statistics
        total_donations = len(donations)
        total_amount = sum(d.get('amount', 0) for d in donations if d.get('type') == 'monetary')
        monetary_count = sum(1 for d in donations if d.get('type') == 'monetary')
        inkind_count = total_donations - monetary_count
        
        stats = {
            'total_donations': total_donations,
            'total_amount': total_amount,
            'monetary_donations': monetary_count,
            'inkind_donations': inkind_count,
            'currency': 'USD'
        }
        
        return jsonify({'stats': stats}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to fetch statistics', 'error': str(e)}), 500
