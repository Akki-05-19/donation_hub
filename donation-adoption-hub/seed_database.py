"""
Database Seed Script for Hope & Home Platform
Populates MongoDB with sample organizations, users, and orphans
"""

from pymongo import MongoClient
from werkzeug.security import generate_password_hash
from datetime import datetime
import sys

# MongoDB Connection String
# IMPORTANT: Replace with your actual MongoDB Atlas connection string
MONGO_URI = "mongodb+srv://username:password@cluster0.mongodb.net/donation_hub?retryWrites=true&w=majority"

def connect_to_database():
    """Connect to MongoDB"""
    try:
        client = MongoClient(MONGO_URI)
        db = client.get_database()
        print("✓ Connected to MongoDB successfully")
        return db
    except Exception as e:
        print(f"✗ Failed to connect to MongoDB: {e}")
        print("\nPlease update the MONGO_URI variable in this script with your MongoDB Atlas connection string")
        sys.exit(1)

def clear_collections(db):
    """Clear existing data (optional - for fresh start)"""
    response = input("\nDo you want to clear existing data? (yes/no): ")
    if response.lower() == 'yes':
        db.users.delete_many({})
        db.organizations.delete_many({})
        db.orphans.delete_many({})
        db.donations.delete_many({})
        db.needs.delete_many({})
        db.adoption_inquiries.delete_many({})
        print("✓ Cleared all collections")

def create_sample_users(db):
    """Create sample users"""
    print("\n📝 Creating sample users...")
    
    users = [
        {
            'email': 'donor@demo.com',
            'password': generate_password_hash('demo123'),
            'name': 'John Donor',
            'role': 'donor',
            'phone': '+1-555-0101',
            'address': '123 Main Street, New York, NY',
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'email': 'org@demo.com',
            'password': generate_password_hash('demo123'),
            'name': 'Sarah Organization',
            'role': 'org_admin',
            'phone': '+1-555-0102',
            'address': '456 Hope Avenue, Boston, MA',
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'email': 'admin@demo.com',
            'password': generate_password_hash('demo123'),
            'name': 'Admin User',
            'role': 'super_admin',
            'phone': '+1-555-0100',
            'address': '789 Admin Plaza, Washington, DC',
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
    ]
    
    result = db.users.insert_many(users)
    user_ids = result.inserted_ids
    print(f"✓ Created {len(users)} sample users")
    return user_ids

def create_sample_organizations(db, admin_user_id):
    """Create sample organizations"""
    print("\n🏢 Creating sample organizations...")
    
    organizations = [
        {
            'name': 'Sunshine Orphanage',
            'type': 'orphanage',
            'address': '123 Hope Street, Los Angeles, CA 90001',
            'location': 'Los Angeles, CA',
            'contact_person': 'Mary Johnson',
            'phone': '+1-555-1001',
            'email': 'info@sunshineorphanage.org',
            'website': 'www.sunshineorphanage.org',
            'description': 'A loving home providing care and education for children ages 0-10. We focus on holistic development and preparing children for bright futures.',
            'mission': 'To provide a safe, nurturing environment where every child can thrive and reach their full potential.',
            'verification_status': 'verified',
            'admin_user_id': str(admin_user_id),
            'photos': ['orphanage1.jpg'],
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'name': 'Hope & Faith Children\'s Trust',
            'type': 'trust',
            'address': '456 Charity Lane, New York, NY 10001',
            'location': 'New York, NY',
            'contact_person': 'David Wilson',
            'phone': '+1-555-1002',
            'email': 'contact@hopefaithtrust.org',
            'website': 'www.hopefaithtrust.org',
            'description': 'Supporting underprivileged children through education, healthcare, and skill development programs across multiple locations.',
            'mission': 'Empowering children through education and creating opportunities for a better tomorrow.',
            'verification_status': 'verified',
            'admin_user_id': str(admin_user_id),
            'photos': ['trust1.jpg'],
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'name': 'Little Angels Orphanage',
            'type': 'orphanage',
            'address': '789 Angel Road, Chicago, IL 60601',
            'location': 'Chicago, IL',
            'contact_person': 'Emily Brown',
            'phone': '+1-555-1003',
            'email': 'info@littleangels.org',
            'website': 'www.littleangels.org',
            'description': 'Dedicated to providing quality care, education, and a family atmosphere for orphaned and abandoned children.',
            'mission': 'Every child deserves love, care, and the chance to succeed in life.',
            'verification_status': 'verified',
            'admin_user_id': str(admin_user_id),
            'photos': ['orphanage2.jpg'],
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'name': 'Rainbow Children\'s Hospital',
            'type': 'hospital',
            'address': '321 Medical Center Drive, Houston, TX 77001',
            'location': 'Houston, TX',
            'contact_person': 'Dr. Robert Chen',
            'phone': '+1-555-1004',
            'email': 'care@rainbowhospital.org',
            'website': 'www.rainbowhospital.org',
            'description': 'Specialized pediatric hospital providing medical care for orphaned children with health conditions and special needs.',
            'mission': 'Healing young lives and providing comprehensive medical care with compassion.',
            'verification_status': 'verified',
            'admin_user_id': str(admin_user_id),
            'photos': ['hospital1.jpg'],
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'name': 'Bright Future Children\'s Home',
            'type': 'orphanage',
            'address': '567 Future Avenue, Miami, FL 33101',
            'location': 'Miami, FL',
            'contact_person': 'Lisa Martinez',
            'phone': '+1-555-1005',
            'email': 'hello@brightfuture.org',
            'website': 'www.brightfuture.org',
            'description': 'Modern facility offering comprehensive care, education, and recreational activities for children in need.',
            'mission': 'Building bright futures one child at a time through love, education, and support.',
            'verification_status': 'verified',
            'admin_user_id': str(admin_user_id),
            'photos': ['orphanage3.jpg'],
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'name': 'Care & Share Foundation',
            'type': 'trust',
            'address': '890 Compassion Street, Seattle, WA 98101',
            'location': 'Seattle, WA',
            'contact_person': 'Michael Anderson',
            'phone': '+1-555-1006',
            'email': 'info@careshare.org',
            'website': 'www.careshare.org',
            'description': 'Non-profit organization working to improve lives of orphaned children through education, nutrition, and healthcare programs.',
            'mission': 'Creating lasting change in children\'s lives through sustainable development programs.',
            'verification_status': 'verified',
            'admin_user_id': str(admin_user_id),
            'photos': ['trust2.jpg'],
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'name': 'Happy Hearts Orphanage',
            'type': 'orphanage',
            'address': '234 Joy Boulevard, Phoenix, AZ 85001',
            'location': 'Phoenix, AZ',
            'contact_person': 'Jennifer Taylor',
            'phone': '+1-555-1007',
            'email': 'contact@happyhearts.org',
            'website': 'www.happyhearts.org',
            'description': 'Providing a warm, family-like environment for children with focus on emotional well-being and academic excellence.',
            'mission': 'Nurturing happy hearts and building confident futures for every child in our care.',
            'verification_status': 'verified',
            'admin_user_id': str(admin_user_id),
            'photos': ['orphanage4.jpg'],
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'name': 'St. Mary\'s Children\'s Hospital',
            'type': 'hospital',
            'address': '678 Healthcare Plaza, Philadelphia, PA 19101',
            'location': 'Philadelphia, PA',
            'contact_person': 'Dr. Amanda White',
            'phone': '+1-555-1008',
            'email': 'admin@stmarychildren.org',
            'website': 'www.stmarychildren.org',
            'description': 'Premier children\'s hospital offering specialized care for orphaned children requiring medical attention and rehabilitation.',
            'mission': 'Providing world-class medical care to children who need it most.',
            'verification_status': 'verified',
            'admin_user_id': str(admin_user_id),
            'photos': ['hospital2.jpg'],
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'name': 'New Beginnings Trust',
            'type': 'trust',
            'address': '912 Fresh Start Road, Denver, CO 80201',
            'location': 'Denver, CO',
            'contact_person': 'Thomas Garcia',
            'phone': '+1-555-1009',
            'email': 'info@newbeginnings.org',
            'website': 'www.newbeginnings.org',
            'description': 'Dedicated to giving orphaned children new opportunities through skill training, education sponsorships, and career guidance.',
            'mission': 'Every ending can be a new beginning - empowering children to write their own success stories.',
            'verification_status': 'verified',
            'admin_user_id': str(admin_user_id),
            'photos': ['trust3.jpg'],
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'name': 'Guardian Angels Children\'s Home',
            'type': 'orphanage',
            'address': '345 Protection Avenue, Atlanta, GA 30301',
            'location': 'Atlanta, GA',
            'contact_person': 'Patricia Lewis',
            'phone': '+1-555-1010',
            'email': 'info@guardianangels.org',
            'website': 'www.guardianangels.org',
            'description': 'Safe haven for children providing comprehensive care, counseling, and preparation for independent living.',
            'mission': 'Being guardian angels for children who need protection, love, and guidance.',
            'verification_status': 'verified',
            'admin_user_id': str(admin_user_id),
            'photos': ['orphanage5.jpg'],
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
    ]
    
    result = db.organizations.insert_many(organizations)
    org_ids = result.inserted_ids
    print(f"✓ Created {len(organizations)} sample organizations")
    return org_ids

def create_sample_needs(db, org_ids):
    """Create sample needs for organizations"""
    print("\n📋 Creating sample needs...")
    
    needs = [
        # Sunshine Orphanage needs
        {
            'org_id': str(org_ids[0]),
            'item_category': 'food',
            'item_description': 'Rice, Wheat, and Essential Groceries',
            'quantity_needed': 100,
            'quantity_received': 25,
            'priority': 'high',
            'status': 'open',
            'created_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[0]),
            'item_category': 'clothes',
            'item_description': 'Winter Clothes for Children (Ages 5-10)',
            'quantity_needed': 50,
            'quantity_received': 10,
            'priority': 'medium',
            'status': 'open',
            'created_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[0]),
            'item_category': 'education',
            'item_description': 'School Supplies - Notebooks, Pencils, Books',
            'quantity_needed': 75,
            'quantity_received': 0,
            'priority': 'high',
            'status': 'open',
            'created_at': datetime.utcnow()
        },
        # Little Angels Orphanage needs
        {
            'org_id': str(org_ids[2]),
            'item_category': 'medical',
            'item_description': 'First Aid Kits and Basic Medicines',
            'quantity_needed': 20,
            'quantity_received': 5,
            'priority': 'high',
            'status': 'open',
            'created_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[2]),
            'item_category': 'food',
            'item_description': 'Fresh Fruits and Vegetables',
            'quantity_needed': 200,
            'quantity_received': 50,
            'priority': 'medium',
            'status': 'open',
            'created_at': datetime.utcnow()
        },
        # Rainbow Hospital needs
        {
            'org_id': str(org_ids[3]),
            'item_category': 'medical',
            'item_description': 'Pediatric Medical Equipment',
            'quantity_needed': 10,
            'quantity_received': 0,
            'priority': 'high',
            'status': 'open',
            'created_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[3]),
            'item_category': 'food',
            'item_description': 'Special Nutrition Food for Patients',
            'quantity_needed': 100,
            'quantity_received': 30,
            'priority': 'high',
            'status': 'open',
            'created_at': datetime.utcnow()
        },
        # Bright Future needs
        {
            'org_id': str(org_ids[4]),
            'item_category': 'education',
            'item_description': 'Computer and Technology Equipment',
            'quantity_needed': 15,
            'quantity_received': 0,
            'priority': 'medium',
            'status': 'open',
            'created_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[4]),
            'item_category': 'clothes',
            'item_description': 'School Uniforms (Various Sizes)',
            'quantity_needed': 60,
            'quantity_received': 20,
            'priority': 'medium',
            'status': 'open',
            'created_at': datetime.utcnow()
        },
        # Happy Hearts needs
        {
            'org_id': str(org_ids[6]),
            'item_category': 'food',
            'item_description': 'Milk Powder and Dairy Products',
            'quantity_needed': 50,
            'quantity_received': 15,
            'priority': 'high',
            'status': 'open',
            'created_at': datetime.utcnow()
        }
    ]
    
    db.needs.insert_many(needs)
    print(f"✓ Created {len(needs)} sample needs")

def create_sample_orphans(db, org_ids):
    """Create sample orphan profiles (anonymized)"""
    print("\n👶 Creating sample orphan profiles...")
    
    orphans = [
        {
            'org_id': str(org_ids[0]),
            'gender': 'female',
            'age_group': 'toddler',
            'brief_description': 'A cheerful toddler who loves painting and playing with dolls. Very sociable and friendly.',
            'health_status': 'healthy',
            'adoption_status': 'available',
            'full_name': '[REDACTED - Admin Access Only]',
            'date_of_birth': '[REDACTED - Admin Access Only]',
            'medical_history': '[REDACTED - Admin Access Only]',
            'background': '[REDACTED - Admin Access Only]',
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[0]),
            'gender': 'male',
            'age_group': 'child',
            'brief_description': 'Energetic boy who enjoys sports and outdoor activities. Good at making friends.',
            'health_status': 'healthy',
            'adoption_status': 'available',
            'full_name': '[REDACTED - Admin Access Only]',
            'date_of_birth': '[REDACTED - Admin Access Only]',
            'medical_history': '[REDACTED - Admin Access Only]',
            'background': '[REDACTED - Admin Access Only]',
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[2]),
            'gender': 'female',
            'age_group': 'infant',
            'brief_description': 'Sweet infant with a bright smile. Loves music and responds well to gentle care.',
            'health_status': 'healthy',
            'adoption_status': 'available',
            'full_name': '[REDACTED - Admin Access Only]',
            'date_of_birth': '[REDACTED - Admin Access Only]',
            'medical_history': '[REDACTED - Admin Access Only]',
            'background': '[REDACTED - Admin Access Only]',
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[2]),
            'gender': 'male',
            'age_group': 'toddler',
            'brief_description': 'Curious toddler who loves books and storytelling. Very intelligent and quick learner.',
            'health_status': 'healthy',
            'adoption_status': 'available',
            'full_name': '[REDACTED - Admin Access Only]',
            'date_of_birth': '[REDACTED - Admin Access Only]',
            'medical_history': '[REDACTED - Admin Access Only]',
            'background': '[REDACTED - Admin Access Only]',
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[4]),
            'gender': 'female',
            'age_group': 'child',
            'brief_description': 'Creative child who loves drawing and music. Very kind and caring towards younger children.',
            'health_status': 'healthy',
            'adoption_status': 'available',
            'full_name': '[REDACTED - Admin Access Only]',
            'date_of_birth': '[REDACTED - Admin Access Only]',
            'medical_history': '[REDACTED - Admin Access Only]',
            'background': '[REDACTED - Admin Access Only]',
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[4]),
            'gender': 'male',
            'age_group': 'child',
            'brief_description': 'Active boy interested in science and nature. Loves exploring and asking questions.',
            'health_status': 'healthy',
            'adoption_status': 'available',
            'full_name': '[REDACTED - Admin Access Only]',
            'date_of_birth': '[REDACTED - Admin Access Only]',
            'medical_history': '[REDACTED - Admin Access Only]',
            'background': '[REDACTED - Admin Access Only]',
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[6]),
            'gender': 'female',
            'age_group': 'infant',
            'brief_description': 'Peaceful infant who loves gentle touches and lullabies. Developing well.',
            'health_status': 'healthy',
            'adoption_status': 'available',
            'full_name': '[REDACTED - Admin Access Only]',
            'date_of_birth': '[REDACTED - Admin Access Only]',
            'medical_history': '[REDACTED - Admin Access Only]',
            'background': '[REDACTED - Admin Access Only]',
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[6]),
            'gender': 'male',
            'age_group': 'toddler',
            'brief_description': 'Playful toddler who enjoys building blocks and puzzles. Very imaginative.',
            'health_status': 'healthy',
            'adoption_status': 'available',
            'full_name': '[REDACTED - Admin Access Only]',
            'date_of_birth': '[REDACTED - Admin Access Only]',
            'medical_history': '[REDACTED - Admin Access Only]',
            'background': '[REDACTED - Admin Access Only]',
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[9]),
            'gender': 'female',
            'age_group': 'child',
            'brief_description': 'Talented girl who loves singing and dancing. Very expressive and artistic.',
            'health_status': 'healthy',
            'adoption_status': 'available',
            'full_name': '[REDACTED - Admin Access Only]',
            'date_of_birth': '[REDACTED - Admin Access Only]',
            'medical_history': '[REDACTED - Admin Access Only]',
            'background': '[REDACTED - Admin Access Only]',
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        },
        {
            'org_id': str(org_ids[9]),
            'gender': 'male',
            'age_group': 'child',
            'brief_description': 'Responsible boy who helps with younger children. Good leadership qualities.',
            'health_status': 'healthy',
            'adoption_status': 'available',
            'full_name': '[REDACTED - Admin Access Only]',
            'date_of_birth': '[REDACTED - Admin Access Only]',
            'medical_history': '[REDACTED - Admin Access Only]',
            'background': '[REDACTED - Admin Access Only]',
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
    ]
    
    db.orphans.insert_many(orphans)
    print(f"✓ Created {len(orphans)} sample orphan profiles")

def print_summary(db):
    """Print database summary"""
    print("\n" + "="*60)
    print("  DATABASE POPULATED SUCCESSFULLY!")
    print("="*60)
    
    users_count = db.users.count_documents({})
    orgs_count = db.organizations.count_documents({})
    orphans_count = db.orphans.count_documents({})
    needs_count = db.needs.count_documents({})
    
    print(f"\n📊 Database Summary:")
    print(f"   • Users: {users_count}")
    print(f"   • Organizations: {orgs_count}")
    print(f"   • Orphan Profiles: {orphans_count}")
    print(f"   • Needs: {needs_count}")
    
    print(f"\n👤 Demo Login Credentials:")
    print(f"   Donor Account:")
    print(f"   • Email: donor@demo.com")
    print(f"   • Password: demo123")
    print(f"\n   Organization Admin:")
    print(f"   • Email: org@demo.com")
    print(f"   • Password: demo123")
    print(f"\n   Super Admin:")
    print(f"   • Email: admin@demo.com")
    print(f"   • Password: demo123")
    
    print(f"\n🌐 Next Steps:")
    print(f"   1. Run your application: python backend/app.py")
    print(f"   2. Open browser: http://localhost:5000")
    print(f"   3. Login with demo credentials")
    print(f"   4. Browse organizations and test features!")
    print("\n" + "="*60 + "\n")

def main():
    """Main function"""
    print("\n" + "="*60)
    print("  Hope & Home - Database Seed Script")
    print("="*60)
    print("\nThis script will populate your MongoDB with sample data:")
    print("• 3 Demo users (donor, org admin, super admin)")
    print("• 10 Organizations")
    print("• 10 Orphan profiles")
    print("• 10 Needs/requirements")
    
    # Connect to database
    db = connect_to_database()
    
    # Clear existing data (optional)
    clear_collections(db)
    
    # Create sample data
    user_ids = create_sample_users(db)
    org_ids = create_sample_organizations(db, user_ids[1])  # Use org_admin as owner
    create_sample_needs(db, org_ids)
    create_sample_orphans(db, org_ids)
    
    # Print summary
    print_summary(db)

if __name__ == "__main__":
    main()
