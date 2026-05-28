-- Users table
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    name TEXT NOT NULL,
    role TEXT NOT NULL,
    phone TEXT,
    address TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Organizations table
CREATE TABLE IF NOT EXISTS organizations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    type TEXT NOT NULL,
    address TEXT NOT NULL,
    location TEXT NOT NULL,
    contact_person TEXT NOT NULL,
    phone TEXT NOT NULL,
    email TEXT NOT NULL,
    website TEXT,
    description TEXT,
    mission TEXT,
    verification_status TEXT DEFAULT 'pending',
    admin_user_id INTEGER NOT NULL,
    photos TEXT, -- Comma-separated or JSON string
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (admin_user_id) REFERENCES users (id)
);

-- Orphans table
CREATE TABLE IF NOT EXISTS orphans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    org_id INTEGER NOT NULL,
    gender TEXT NOT NULL,
    age_group TEXT NOT NULL,
    brief_description TEXT NOT NULL,
    health_status TEXT NOT NULL,
    adoption_status TEXT DEFAULT 'available',
    full_name TEXT, -- Redacted for non-admins
    date_of_birth TEXT, -- Redacted for non-admins
    medical_history TEXT, -- Redacted for non-admins
    background TEXT, -- Redacted for non-admins
    photos TEXT, -- Comma-separated or JSON string
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (org_id) REFERENCES organizations (id)
);

-- Donations table
CREATE TABLE IF NOT EXISTS donations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    donor_id INTEGER, -- Optional, for registered users
    org_id INTEGER NOT NULL,
    amount REAL,
    currency TEXT DEFAULT 'USD',
    donation_type TEXT NOT NULL, -- 'money' or 'items'
    item_description TEXT,
    status TEXT DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (donor_id) REFERENCES users (id),
    FOREIGN KEY (org_id) REFERENCES organizations (id)
);

-- Needs table
CREATE TABLE IF NOT EXISTS needs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    org_id INTEGER NOT NULL,
    item_category TEXT NOT NULL,
    item_description TEXT NOT NULL,
    quantity_needed INTEGER NOT NULL,
    quantity_received INTEGER DEFAULT 0,
    priority TEXT NOT NULL,
    status TEXT DEFAULT 'open',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (org_id) REFERENCES organizations (id)
);

-- Adoption Inquiries table
CREATE TABLE IF NOT EXISTS adoption_inquiries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    orphan_id INTEGER NOT NULL,
    inquirer_name TEXT NOT NULL,
    inquirer_email TEXT NOT NULL,
    inquirer_phone TEXT,
    message TEXT,
    status TEXT DEFAULT 'pending',
    notes TEXT,
    inquiry_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (orphan_id) REFERENCES orphans (id)
);
-- Emergency Alerts table
CREATE TABLE IF NOT EXISTS emergency_alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    message TEXT NOT NULL,
    priority TEXT DEFAULT 'high', -- 'high', 'emergency'
    is_active INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
