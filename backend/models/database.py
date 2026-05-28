import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os

class Database:
    """SQLite Database connection handler"""
    
    def __init__(self, db_path):
        self.db_path = db_path
        self.init_db()
        
    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def init_db(self):
        """Initialize database with schema"""
        schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
        with open(schema_path, 'r') as f:
            schema = f.read()
        
        conn = self.get_connection()
        conn.executescript(schema)
        conn.close()

class User:
    """User model for donors, org_admins, and super_admins"""
    
    @staticmethod
    def create(db, user_data):
        """Create a new user"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        # Hash password
        if not user_data['password'].startswith('scrypt:'):
             user_data['password'] = generate_password_hash(user_data['password'])
        
        try:
            cursor.execute(
                "INSERT INTO users (email, password, name, role, phone, address) VALUES (?, ?, ?, ?, ?, ?)",
                (user_data['email'], user_data['password'], user_data['name'], user_data['role'], user_data.get('phone'), user_data.get('address'))
            )
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            return None
        finally:
            conn.close()
    
    @staticmethod
    def find_by_email(db, email):
        """Find user by email"""
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
        user = cursor.fetchone()
        conn.close()
        return dict(user) if user else None
    
    @staticmethod
    def find_by_id(db, user_id):
        """Find user by ID"""
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        user = cursor.fetchone()
        conn.close()
        return dict(user) if user else None
    
    @staticmethod
    def verify_password(stored_password, provided_password):
        """Verify password"""
        return check_password_hash(stored_password, provided_password)
    
    @staticmethod
    def update(db, user_id, update_data):
        """Update user"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        fields = []
        values = []
        for key, value in update_data.items():
            fields.append(f"{key} = ?")
            values.append(value)
        
        values.append(user_id)
        query = f"UPDATE users SET {', '.join(fields)}, updated_at = CURRENT_TIMESTAMP WHERE id = ?"
        
        cursor.execute(query, values)
        conn.commit()
        conn.close()
        return True

class Organization:
    """Organization model"""
    
    @staticmethod
    def create(db, org_data):
        """Create a new organization"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                """INSERT INTO organizations (name, type, address, location, contact_person, phone, email, website, description, mission, verification_status, admin_user_id, photos) 
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'pending', ?, ?)""",
                (org_data['name'], org_data['type'], org_data['address'], org_data['location'], org_data['contact_person'], org_data['phone'], org_data['email'], org_data.get('website'), org_data.get('description'), org_data.get('mission'), org_data['admin_user_id'], str(org_data.get('photos', [])))
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()
    
    @staticmethod
    def update(db, org_id, update_data):
        """Update organization"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        fields = []
        values = []
        for key, value in update_data.items():
            fields.append(f"{key} = ?")
            values.append(value)
        
        # Convert list/dict fields to string if necessary
        for i, val in enumerate(values):
            if isinstance(val, (list, dict)):
                values[i] = str(val)
        
        values.append(org_id)
        query = f"UPDATE organizations SET {', '.join(fields)} WHERE id = ?"
        
        cursor.execute(query, values)
        conn.commit()
        conn.close()
        return True

    @staticmethod
    def find_all(db, filters=None):
        """Find all organizations with optional filters"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        query = "SELECT * FROM organizations"
        params = []
        
        if filters:
            conditions = []
            for key, value in filters.items():
                conditions.append(f"{key} = ?")
                params.append(value)
            if conditions:
                query += " WHERE " + " AND ".join(conditions)
                
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    @staticmethod
    def find_by_id(db, org_id):
        """Find organization by ID"""
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM organizations WHERE id = ?", (org_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None

class Orphan:
    """Orphan model"""
    
    @staticmethod
    def create(db, orphan_data):
        """Create a new orphan profile"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                """INSERT INTO orphans (org_id, gender, age_group, brief_description, health_status, adoption_status, full_name, date_of_birth, medical_history, background, photos) 
                   VALUES (?, ?, ?, ?, ?, 'available', ?, ?, ?, ?, ?)""",
                (orphan_data['org_id'], orphan_data['gender'], orphan_data['age_group'], orphan_data['brief_description'], orphan_data['health_status'], orphan_data['full_name'], orphan_data['date_of_birth'], orphan_data['medical_history'], orphan_data['background'], str(orphan_data.get('photos', [])))
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()
    
    @staticmethod
    def find_all_public(db, filters=None):
        """Find all orphans with anonymized data for public view"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        query = "SELECT id, gender, age_group, brief_description, health_status, org_id, photos, created_at FROM orphans WHERE adoption_status = 'available'"
        params = []
        
        if filters:
            conditions = []
            for key, value in filters.items():
                conditions.append(f"{key} = ?")
                params.append(value)
            if conditions:
                query += " AND " + " AND ".join(conditions)
                
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    @staticmethod
    def find_by_id(db, orphan_id, full_data=False):
        """Find orphan by ID"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        if full_data:
            cursor.execute("SELECT * FROM orphans WHERE id = ?", (orphan_id,))
        else:
            cursor.execute("SELECT id, gender, age_group, brief_description, health_status, org_id, photos, created_at FROM orphans WHERE id = ?", (orphan_id,))
            
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None

    @staticmethod
    def update(db, orphan_id, update_data):
        """Update orphan profile"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        fields = []
        values = []
        for key, value in update_data.items():
            fields.append(f"{key} = ?")
            if isinstance(value, (list, dict)):
                values.append(str(value))
            else:
                values.append(value)
        
        values.append(orphan_id)
        query = f"UPDATE orphans SET {', '.join(fields)}, updated_at = CURRENT_TIMESTAMP WHERE id = ?"
        
        cursor.execute(query, values)
        conn.commit()
        conn.close()
        return True

    @staticmethod
    def delete(db, orphan_id):
        """Delete orphan profile"""
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM orphans WHERE id = ?", (orphan_id,))
        conn.commit()
        conn.close()
        return True

class Need:
    """Needs model"""
    
    @staticmethod
    def create(db, need_data):
        """Create a new need"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                """INSERT INTO needs (org_id, item_category, item_description, quantity_needed, quantity_received, priority, status) 
                   VALUES (?, ?, ?, ?, 0, ?, 'open')""",
                (need_data['org_id'], need_data['item_category'], need_data['item_description'], need_data['quantity_needed'], need_data['priority'])
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()
    
    @staticmethod
    def find_by_org(db, org_id):
        """Find needs by organization"""
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM needs WHERE org_id = ?", (org_id,))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    @staticmethod
    def find_all(db, filters=None):
        """Find all needs"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        query = "SELECT * FROM needs WHERE status = 'open'"
        params = []
        
        if filters:
            for key, value in filters.items():
                query += f" AND {key} = ?"
                params.append(value)
                
        query += " ORDER BY created_at DESC"
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

class Donation:
    """Donation model"""
    
    @staticmethod
    def create(db, donation_data):
        """Create a new donation"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                """INSERT INTO donations (donor_id, org_id, amount, currency, donation_type, item_description, status) 
                   VALUES (?, ?, ?, ?, ?, ?, 'pending')""",
                (donation_data.get('donor_id'), donation_data['org_id'], donation_data.get('amount'), donation_data.get('currency', 'USD'), donation_data['donation_type'], donation_data.get('item_description'))
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()

    @staticmethod
    def find_by_id(db, donation_id):
        """Find donation by ID"""
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM donations WHERE id = ?", (donation_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None

    @staticmethod
    def find_all(db, filters=None):
        """Find all donations"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        query = "SELECT * FROM donations"
        params = []
        
        if filters:
            conditions = []
            for key, value in filters.items():
                conditions.append(f"{key} = ?")
                params.append(value)
            if conditions:
                query += " WHERE " + " AND ".join(conditions)
        
        query += " ORDER BY created_at DESC"
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

class AdoptionInquiry:
    """Adoption inquiry model"""
    
    @staticmethod
    def create(db, inquiry_data):
        """Create a new adoption inquiry"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                """INSERT INTO adoption_inquiries (orphan_id, inquirer_name, inquirer_email, inquirer_phone, message, status) 
                   VALUES (?, ?, ?, ?, ?, 'pending')""",
                (inquiry_data['orphan_id'], inquiry_data['inquirer_name'], inquiry_data['inquirer_email'], inquiry_data.get('inquirer_phone'), inquiry_data.get('message'))
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()

    @staticmethod
    def find_all(db, filters=None):
        """Find all inquiries"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        query = "SELECT * FROM adoption_inquiries"
        params = []
        
        if filters:
            conditions = []
            for key, value in filters.items():
                conditions.append(f"{key} = ?")
                params.append(value)
            if conditions:
                query += " WHERE " + " AND ".join(conditions)
        
        query += " ORDER BY inquiry_date DESC"
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
class EmergencyAlert:
    """Emergency Alerts model"""
    
    @staticmethod
    def create(db, alert_data):
        """Create a new emergency alert"""
        conn = db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                "INSERT INTO emergency_alerts (title, message, priority) VALUES (?, ?, ?)",
                (alert_data['title'], alert_data['message'], alert_data.get('priority', 'high'))
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()

    @staticmethod
    def find_active(db):
        """Find all active alerts"""
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM emergency_alerts WHERE is_active = 1 ORDER BY created_at DESC")
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    @staticmethod
    def deactivate(db, alert_id):
        """Deactivate an alert"""
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE emergency_alerts SET is_active = 0 WHERE id = ?", (alert_id,))
        conn.commit()
        conn.close()
        return True
