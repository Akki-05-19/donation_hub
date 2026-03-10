"""
Database Seed Script for Hope & Home Platform (SQLite)
Populates SQLite database with sample organizations, users, and orphans
"""

import sys
import os
from datetime import datetime
from werkzeug.security import generate_password_hash

# Ensure we can import from backend
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.models.database import Database, User, Organization, Orphan, Need, Donation

def connect_to_database():
    """Connect to SQLite Database"""
    try:
        instance_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'instance')
        os.makedirs(instance_path, exist_ok=True)
        db_path = os.path.join(instance_path, 'donation_hub.db')
        
        db = Database(db_path)
        print(f"✓ Connected to SQLite database: {db_path}")
        return db
    except Exception as e:
        print(f"✗ Failed to connect to database: {e}")
        sys.exit(1)

def clear_collections(db):
    """Clear existing data"""
    response = input("\nDo you want to clear existing data? (yes/no): ")
    if response.lower() == 'yes':
        conn = db.get_connection()
        cursor = conn.cursor()
        tables = ['adoption_inquiries', 'needs', 'donations', 'orphans', 'organizations', 'users']
        for table in tables:
            cursor.execute(f"DELETE FROM {table}")
        conn.commit()
        conn.close()
        print("✓ Cleared all tables")

def create_sample_users(db):
    """Create sample users"""
    print("\n📝 Creating sample users...")
    
    users = [
        {
            'email': 'donor@demo.com',
            'password': 'demo123',
            'name': 'John Donor',
            'role': 'donor',
            'phone': '+1-555-0101',
            'address': '123 Main Street, New York, NY'
        },
        {
            'email': 'org@demo.com',
            'password': 'demo123',
            'name': 'Sarah Organization',
            'role': 'org_admin',
            'phone': '+1-555-0102',
            'address': '456 Hope Avenue, Boston, MA'
        },
        {
            'email': 'admin@demo.com',
            'password': 'demo123',
            'name': 'Admin User',
            'role': 'super_admin',
            'phone': '+1-555-0100',
            'address': '789 Admin Plaza, Washington, DC'
        }
    ]
    
    user_ids = []
    for user in users:
        user_id = User.create(db, user)
        if user_id:
            user_ids.append(user_id)
            
    print(f"✓ Created {len(user_ids)} sample users")
    return user_ids

def create_sample_organizations(db, admin_user_id):
    """Create sample organizations"""
    print("\n🏢 Creating sample organizations...")
    
    organizations = [
        # --- Orphanages ---
        {
            'name': 'Sunshine Orphanage',
            'type': 'orphanage',
            'address': '123 Hope Street, Los Angeles, CA 90001',
            'location': 'Los Angeles, CA',
            'contact_person': 'Mary Johnson',
            'phone': '+1-555-1001',
            'email': 'info@sunshineorphanage.org',
            'website': 'www.sunshineorphanage.org',
            'description': 'Sunshine Orphanage is a beacon of hope in Los Angeles. We provide specialized care for infants and toddlers in a safe, nurturing environment.',
            'mission': 'To provide every child with the love and educational foundation they need to thrive.',
            'admin_user_id': admin_user_id,
            'photos': ['org-orphanage.jpg']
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
            'description': 'Little Angels has been serving the Chicago community for over 20 years, focusing on holistic development and creative expression.',
            'mission': 'Empowering children through creativity and stable care.',
            'admin_user_id': admin_user_id,
            'photos': ['orphan-slider-1.png']
        },
        {
            'name': 'St. Mary\'s Home for Children',
            'type': 'orphanage',
            'address': '101 Grace Lane, Boston, MA 02108',
            'location': 'Boston, MA',
            'contact_person': 'Sister Sarah',
            'phone': '+1-555-1011',
            'email': 'contact@stmaryshome.org',
            'website': 'www.stmaryshome.org',
            'description': 'A historic institution in Boston providing a compassionate home for children of all ages.',
            'mission': 'Service and love in the spirit of grace.',
            'admin_user_id': admin_user_id,
            'photos': ['orphan-slider-2.png']
        },
        {
            'name': 'New Horizons Orphanage',
            'type': 'orphanage',
            'address': '202 Future Blvd, Seattle, WA 98101',
            'location': 'Seattle, WA',
            'contact_person': 'Robert Chen',
            'phone': '+1-555-1012',
            'email': 'info@newhorizons.org',
            'website': 'www.newhorizons.org',
            'description': 'Modern facilities focusing on technology and arts for teenagers.',
            'mission': 'Preparing the next generation for a digital world.',
            'admin_user_id': admin_user_id,
            'photos': ['orphan-slider-3.png']
        },
        {
            'name': 'Safe Haven Kids',
            'type': 'orphanage',
            'address': '303 Shelter Ave, Austin, TX 78701',
            'location': 'Austin, TX',
            'contact_person': 'Linda Martinez',
            'phone': '+1-555-1013',
            'email': 'support@safehavenkids.org',
            'website': 'www.safehavenkids.org',
            'description': 'Specializing in emergency placement and long-term stability for displaced children.',
            'mission': 'Safety today, success tomorrow.',
            'admin_user_id': admin_user_id,
            'photos': ['home-slider-1.png']
        },
        {
            'name': 'Happy Hearts Home',
            'type': 'orphanage',
            'address': '404 Joy Street, Miami, FL 33101',
            'location': 'Miami, FL',
            'contact_person': 'Carlos Rodriguez',
            'phone': '+1-555-1014',
            'email': 'hello@happyhearts.org',
            'website': 'www.happyhearts.org',
            'description': 'A vibrant home in Miami focusing on outdoor activities and sports.',
            'mission': 'Happy hearts make healthy lives.',
            'admin_user_id': admin_user_id,
            'photos': ['home-slider-2.png']
        },
        {
            'name': 'Guardian Angels Orphanage',
            'type': 'orphanage',
            'address': '505 Wing Lane, Denver, CO 80202',
            'location': 'Denver, CO',
            'contact_person': 'Patricia White',
            'phone': '+1-555-1015',
            'email': 'contact@guardianangels.org',
            'website': 'www.guardianangels.org',
            'description': 'Providing a protective and nurturing environment for children in the Rockies.',
            'mission': 'Guardian care for every local child in need.',
            'admin_user_id': admin_user_id,
            'photos': ['home-slider-3.png']
        },
        {
            'name': 'Blossom Children\'s Home',
            'type': 'orphanage',
            'address': '606 Flower Road, Portland, OR 97205',
            'location': 'Portland, OR',
            'contact_person': 'James Wilson',
            'phone': '+1-555-1016',
            'email': 'info@blossomhome.org',
            'website': 'www.blossomhome.org',
            'description': 'Focusing on environmental education and sustainable living.',
            'mission': 'Growing together with nature.',
            'admin_user_id': admin_user_id,
            'photos': ['waiting-1.png']
        },
        {
            'name': 'Sunrise Care Palace',
            'type': 'orphanage',
            'address': '707 Morning Ave, Phoenix, AZ 85001',
            'location': 'Phoenix, AZ',
            'contact_person': 'Jennifer Lee',
            'phone': '+1-555-1017',
            'email': 'care@sunrisepalace.org',
            'website': 'www.sunrisepalace.org',
            'description': 'A state-of-the-art facility providing 24/7 care and support.',
            'mission': 'A new day, a new hope.',
            'admin_user_id': admin_user_id,
            'photos': ['waiting-2.png']
        },
        {
            'name': 'Harmony House',
            'type': 'orphanage',
            'address': '808 Peace Blvd, Nashville, TN 37203',
            'location': 'Nashville, TN',
            'contact_person': 'David Taylor',
            'phone': '+1-555-1018',
            'email': 'info@harmonyhouse.org',
            'website': 'www.harmonyhouse.org',
            'description': 'Integrating music therapy and arts into daily life.',
            'mission': 'Harmony in living, melody in life.',
            'admin_user_id': admin_user_id,
            'photos': ['waiting-3.png']
        },

        # --- Trusts ---
        {
            'name': 'Hope & Faith Children\'s Trust',
            'type': 'trust',
            'address': '456 Charity Lane, New York, NY 10001',
            'location': 'New York, NY',
            'contact_person': 'David Wilson',
            'phone': '+1-555-1002',
            'email': 'contact@hopefaithtrust.org',
            'website': 'www.hopefaithtrust.org',
            'description': 'A flagship trust in NY providing massive support for children\'s education.',
            'mission': 'Faith in a better future for every child.',
            'admin_user_id': admin_user_id,
            'photos': ['org-trust.jpg']
        },
        {
            'name': 'Global Education Trust',
            'type': 'trust',
            'address': '101 Knowledge Way, San Francisco, CA 94105',
            'location': 'San Francisco, CA',
            'contact_person': 'Dr. Alice Chen',
            'phone': '+1-555-2001',
            'email': 'info@globaledu.org',
            'website': 'www.globaledu.org',
            'description': 'Focusing on building schools and providing digital literacy in remote areas.',
            'mission': 'No child left behind in the digital age.',
            'admin_user_id': admin_user_id,
            'photos': ['success-story-5.png']
        },
        {
            'name': 'Better Future Foundation',
            'type': 'trust',
            'address': '202 Progress St, Atlanta, GA 30303',
            'location': 'Atlanta, GA',
            'contact_person': 'Michael Jordan',
            'phone': '+1-555-2002',
            'email': 'grants@betterfuture.org',
            'website': 'www.betterfuture.org',
            'description': 'Providing long-term grants for child welfare and social security.',
            'mission': 'Investing in a brighter tomorrow.',
            'admin_user_id': admin_user_id,
            'photos': ['how-it-works-2.png']
        },
        {
            'name': 'Children\'s Health Fund',
            'type': 'trust',
            'address': '303 Wellness Blvd, Houston, TX 77002',
            'location': 'Houston, TX',
            'contact_person': 'Sarah Connor',
            'phone': '+1-555-2003',
            'email': 'health@childfund.org',
            'website': 'www.childfund.org',
            'description': 'A multi-state trust providing medical financial aid for rare diseases.',
            'mission': 'Health for every child, regardless of income.',
            'admin_user_id': admin_user_id,
            'photos': ['cta-slider-1.png']
        },
        {
            'name': 'Empower Youth Alliance',
            'type': 'trust',
            'address': '404 Strength Lane, Philadelphia, PA 19106',
            'location': 'Philadelphia, PA',
            'contact_person': 'Kevin Hart',
            'phone': '+1-555-2004',
            'email': 'contact@empoweryouth.org',
            'website': 'www.empoweryouth.org',
            'description': 'Mentorship and skill development programs for underprivileged youth.',
            'mission': 'Empowerment through mentorship.',
            'admin_user_id': admin_user_id,
            'photos': ['success-story-2.png']
        },
        {
            'name': 'Community Care Trust',
            'type': 'trust',
            'address': '505 Unity Drive, Detroit, MI 48226',
            'location': 'Detroit, MI',
            'contact_person': 'Diana Ross',
            'phone': '+1-555-2005',
            'email': 'info@communitycare.org',
            'website': 'www.communitycare.org',
            'description': 'Local community trust in Detroit supporting neighborhood shelters.',
            'mission': 'Feeding the spirit of the community.',
            'admin_user_id': admin_user_id,
            'photos': ['cta-slider-2.png']
        },
        {
            'name': 'Bright Minds Scholarship',
            'type': 'trust',
            'address': '606 Smart St, Boston, MA 02215',
            'location': 'Boston, MA',
            'contact_person': 'Matt Damon',
            'phone': '+1-555-2006',
            'email': 'apply@brightminds.org',
            'website': 'www.brightminds.org',
            'description': 'Dedicated scholarship fund for exceptionally gifted children from orphanages.',
            'mission': 'Talent is universal, opportunity is not.',
            'admin_user_id': admin_user_id,
            'photos': ['how-it-works-1.png']
        },
        {
            'name': 'Secure Life Trust',
            'type': 'trust',
            'address': '707 Safety Ave, San Diego, CA 92101',
            'location': 'San Diego, CA',
            'contact_person': 'Tony Hawk',
            'phone': '+1-555-2007',
            'email': 'secure@lifetrust.org',
            'website': 'www.lifetrust.org',
            'description': 'A safety net trust providing life insurance and savings accounts for orphans.',
            'mission': 'Financial security for life.',
            'admin_user_id': admin_user_id,
            'photos': ['cta-slider-3.png']
        },
        {
            'name': 'Nature\'s Gift Foundation',
            'type': 'trust',
            'address': '808 Green Way, Portland, OR 97204',
            'location': 'Portland, OR',
            'contact_person': 'Ivy Robinson',
            'phone': '+1-555-2008',
            'email': 'nature@giftfoundation.org',
            'website': 'www.giftfoundation.org',
            'description': 'Environmental preservation trust that hosts outdoor camps for children.',
            'mission': 'Love for the planet, love for the child.',
            'admin_user_id': admin_user_id,
            'photos': ['how-it-works-4.png']
        },
        {
            'name': 'Civic Duty Alliance',
            'type': 'trust',
            'address': '909 Citizen Blvd, Washington, DC 20001',
            'location': 'Washington, DC',
            'contact_person': 'Steve Rogers',
            'phone': '+1-555-2009',
            'email': 'duty@civicalliance.org',
            'website': 'www.civicalliance.org',
            'description': 'Promoting civic responsibilities and community service from a young age.',
            'mission': 'Duty, Honor, Child.',
            'admin_user_id': admin_user_id,
            'photos': ['cta-background.png']
        },

        # --- Hospitals ---
        {
            'name': 'City General Hospital',
            'type': 'hospital',
            'address': '100 Medical Center Dr, New York, NY 10016',
            'location': 'New York, NY',
            'contact_person': 'Dr. Stephen Strange',
            'phone': '+1-555-3001',
            'email': 'contact@citygeneral.org',
            'website': 'www.citygeneral.org',
            'description': 'The largest children\'s hospital in the Northeast, featuring advanced neurosurgery.',
            'mission': 'Advanced care for delicate lives.',
            'admin_user_id': admin_user_id,
            'photos': ['org-hospital.jpg']
        },
        {
            'name': 'Mercy Children\'s Hospital',
            'type': 'hospital',
            'address': '200 Care Lane, Chicago, IL 60611',
            'location': 'Chicago, IL',
            'contact_person': 'Nurse Jackie',
            'phone': '+1-555-3002',
            'email': 'info@mercychildrens.org',
            'website': 'www.mercychildrens.org',
            'description': 'Famed for its pediatric oncology department and compassionate hospice care.',
            'mission': 'Mercy in every touch.',
            'admin_user_id': admin_user_id,
            'photos': ['org-hospital-2.png']
        },
        {
            'name': 'Sunrise Pediatric Center',
            'type': 'hospital',
            'address': '300 Sunny Blvd, Miami, FL 33136',
            'location': 'Miami, FL',
            'contact_person': 'Dr. Gregory House',
            'phone': '+1-555-3003',
            'email': 'admin@sunrisepediatric.org',
            'website': 'www.sunrisepediatric.org',
            'description': 'A bright, child-friendly environment specializing in diagnostics and rare diseases.',
            'mission': 'Searching for every answer.',
            'admin_user_id': admin_user_id,
            'photos': ['how-it-works-3.png']
        },
        {
            'name': 'Hope Medical Institute',
            'type': 'hospital',
            'address': '400 Healing Way, Los Angeles, CA 90033',
            'location': 'Los Angeles, CA',
            'contact_person': 'Dr. Meredith Gray',
            'phone': '+1-555-3004',
            'email': 'contact@hopemedical.org',
            'website': 'www.hopemedical.org',
            'description': 'Leading research institute in Los Angeles for pediatric genetics.',
            'mission': 'Genetics, Hope, Life.',
            'admin_user_id': admin_user_id,
            'photos': ['success-story-3.png']
        },
        {
            'name': 'Sacred Heart Hospital',
            'type': 'hospital',
            'address': '500 Heart St, Seattle, WA 98104',
            'location': 'Seattle, WA',
            'contact_person': 'Dr. John Dorian',
            'phone': '+1-555-3005',
            'email': 'info@sacredheart.org',
            'website': 'www.sacredheart.org',
            'description': 'A teaching hospital with a strong focus on community health and vaccinations.',
            'mission': 'Teaching today to heal tomorrow.',
            'admin_user_id': admin_user_id,
            'photos': ['verified-org.jpg']
        },
        {
            'name': 'Royal Care Hospital',
            'type': 'hospital',
            'address': '600 King Blvd, Atlanta, GA 30308',
            'location': 'Atlanta, GA',
            'contact_person': 'Dr. Latifa Queen',
            'phone': '+1-555-3006',
            'email': 'royal@carehospital.org',
            'website': 'www.carehospital.org',
            'description': 'Providing high-end private care with a charitable foundation for low-income families.',
            'mission': 'Excellence is standard.',
            'admin_user_id': admin_user_id,
            'photos': ['org-hospital-3.png']
        },
        {
            'name': 'Unity Health Center',
            'type': 'hospital',
            'address': '700 United Way, Denver, CO 80218',
            'location': 'Denver, CO',
            'contact_person': 'Dr. Martha Watson',
            'phone': '+1-555-3007',
            'email': 'unity@healthcenter.org',
            'website': 'www.healthcenter.org',
            'description': 'Combining traditional and alternative therapies for holistic child recovery.',
            'mission': 'United for wholleness.',
            'admin_user_id': admin_user_id,
            'photos': ['org-hospital-4.png']
        },
        {
            'name': 'Valley General Hospital',
            'type': 'hospital',
            'address': '800 Valley Rd, Phoenix, AZ 85006',
            'location': 'Phoenix, AZ',
            'contact_person': 'Dr. Michaela Quinn',
            'phone': '+1-555-3008',
            'email': 'info@valleygeneral.org',
            'website': 'www.valleygeneral.org',
            'description': 'A regional leader in trauma care and emergency pediatric services.',
            'mission': 'Fast care, lasting health.',
            'admin_user_id': admin_user_id,
            'photos': ['success-story-1.png']
        },
        {
            'name': 'Lakeside Children\'s Clinic',
            'type': 'hospital',
            'address': '900 Lake Dr, Chicago, IL 60614',
            'location': 'Chicago, IL',
            'contact_person': 'Dr. Andre Young',
            'phone': '+1-555-3009',
            'email': 'clinic@lakeside.org',
            'website': 'www.lakeside.org',
            'description': 'Specializing in behavioral health and developmental speech therapy.',
            'mission': 'Finding every child\'s voice.',
            'admin_user_id': admin_user_id,
            'photos': ['success-story-4.png']
        },
        {
            'name': 'Crossroads Medical Center',
            'type': 'hospital',
            'address': '1000 Main St, Dallas, TX 75246',
            'location': 'Dallas, TX',
            'contact_person': 'Dr. Phil McGraw',
            'phone': '+1-555-3010',
            'email': 'help@crossroadsmed.org',
            'website': 'www.crossroadsmed.org',
            'description': 'Modern facility in Dallas with a focus on pediatric diabetes and nutrition.',
            'mission': 'Nutritional health for a better life.',
            'admin_user_id': admin_user_id,
            'photos': ['donate-hero.jpg']
        }
    ]
    
    org_ids = []
    for org in organizations:
        org_id = Organization.create(db, org)
        # Manually verify for demo purposes
        Organization.update(db, org_id, {'verification_status': 'verified'})
        org_ids.append(org_id)
        
    print(f"✓ Created {len(org_ids)} sample organizations (Verified)")
    return org_ids

def create_sample_needs(db, org_ids):
    """Create sample needs"""
    print("\n📋 Creating sample needs...")
    
    # Needs for several organizations
    for i in range(min(5, len(org_ids))):
        needs = [
            {
                'org_id': org_ids[i],
                'item_category': 'food',
                'item_description': 'Essential Groceries and Baby Food',
                'quantity_needed': 100 + (i * 10),
                'priority': 'high'
            },
            {
                'org_id': org_ids[i],
                'item_category': 'meds',
                'item_description': 'First Aid Kits and Vitamins',
                'quantity_needed': 50,
                'priority': 'medium'
            }
        ]
        
        for need in needs:
            Need.create(db, need)
            
    print(f"✓ Created sample needs")

def create_sample_orphans(db, org_ids):
    """Create sample orphans"""
    print("\n👶 Creating sample orphan profiles...")
    
    if len(org_ids) > 0:
        names = ["Emily", "Liam", "Sophia", "Noah", "Ava", "Ethan", "Isabella", "Mason", "Mia", "Jacob", "Harper", "William"]
        genders = ["female", "male", "female", "male", "female", "male", "female", "male", "female", "male", "female", "male"]
        age_groups = ["toddler", "child", "infant", "child", "toddler", "child", "infant", "child", "toddler", "child", "infant", "child"]
        
        orphans = []
        for i in range(12):
            orphans.append({
                'org_id': org_ids[i % len(org_ids)],
                'gender': genders[i],
                'age_group': age_groups[i],
                'brief_description': f'A wonderful {age_groups[i]} named {names[i]} who brings joy to everyone.',
                'health_status': 'healthy',
                'full_name': f'{names[i]} Smith',
                'date_of_birth': f'{2024 - (i % 5)}-01-01',
                'medical_history': 'Healthy with regular checkups',
                'background': 'Waiting for a loving family.',
                'photos': [f'child-{i+1}.png']
            })
        
        for orphan in orphans:
            Orphan.create(db, orphan)
            
    print(f"✓ Created {len(orphans)} sample orphans")

def main():
    print("\n" + "="*60)
    print("  Hope & Home - SQLite Database Seed Script")
    print("="*60)
    
    db = connect_to_database()
    clear_collections(db)
    
    user_ids = create_sample_users(db)
    # Using the second user (org_admin) as the admin for organizations
    if len(user_ids) >= 2:
        org_ids = create_sample_organizations(db, user_ids[1])
        create_sample_needs(db, org_ids)
        create_sample_orphans(db, org_ids)
    
    print("\n" + "="*60)
    print("  DATABASE POPULATED SUCCESSFULLY!")
    print("="*60)

if __name__ == "__main__":
    main()
