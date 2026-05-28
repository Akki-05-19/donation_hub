# Hope & Home - Donation and Adoption Hub

A full-stack web application connecting donors and potential adoptive parents with verified orphanages, trusts, and hospitals to support children in need.

## 🌟 Features

### Public Features
- **Browse Organizations**: View verified orphanages, trusts, and hospitals
- **Search & Filter**: Find organizations by type and location
- **Anonymized Orphan Profiles**: View children available for adoption (with privacy protection)
- **Donation System**: Support organizations with monetary or in-kind donations
- **Adoption Inquiry**: Submit adoption applications with detailed process guide
- **Success Stories**: Read testimonials from donors and adoptive parents
- **Transparency**: See how donations are used and organization verification status

### Donor Features
- Secure user registration and authentication
- Make one-time or recurring monetary donations
- Coordinate in-kind donations (food, clothes, medical supplies)
- View donation history and receipts
- Track impact of contributions
- Submit adoption inquiries

### Organization Admin Features
- Manage organization profile and information
- Update needs list for in-kind donations
- Manage orphan profiles (with strict privacy controls)
- View donation history
- Respond to adoption inquiries
- Upload documents securely

### Super Admin Features
- Verify and manage all organizations
- Oversee all donations and adoption inquiries
- User management and role assignment
- Platform analytics and reporting
- Content moderation
- System configuration

## 🛠️ Technology Stack

### Backend
- **Framework**: Flask (Python)
- **Database**: MongoDB Atlas
- **Authentication**: JWT (JSON Web Tokens)
- **Security**: bcrypt for password hashing
- **API**: RESTful API architecture

### Frontend
- **HTML5** for structure
- **Tailwind CSS** for responsive styling
- **Vanilla JavaScript** for interactivity
- **Font Awesome** for icons

## 📋 Prerequisites

- Python 3.8 or higher
- MongoDB Atlas account (free tier available)
- Modern web browser

## 🚀 Installation & Setup

### 1. Clone or Download the Project

```bash
cd donation-adoption-hub
```

### 2. Set Up MongoDB Atlas

1. Create a free account at [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create a new cluster
3. Create a database user with read/write permissions
4. Get your connection string (it looks like: `mongodb+srv://username:password@cluster0.mongodb.net/...`)
5. Whitelist your IP address (or use 0.0.0.0/0 for development)

### 3. Configure the Application

Edit `backend/config/config.py` and update the MongoDB URI:

```python
MONGO_URI = 'mongodb+srv://YOUR_USERNAME:YOUR_PASSWORD@YOUR_CLUSTER.mongodb.net/donation_hub?retryWrites=true&w=majority'
```

Replace:
- `YOUR_USERNAME` with your MongoDB username
- `YOUR_PASSWORD` with your MongoDB password
- `YOUR_CLUSTER` with your cluster name

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install flask flask-cors pymongo bcrypt pyjwt python-dotenv werkzeug
```

### 5. Run the Application

```bash
python backend/app.py
```

The application will start on `http://localhost:5000`

### 6. Access the Application

Open your web browser and navigate to:
- **Homepage**: http://localhost:5000
- **Login**: http://localhost:5000/login.html
- **Register**: http://localhost:5000/register.html
- **Organizations**: http://localhost:5000/organizations.html

## 📁 Project Structure

```
donation-adoption-hub/
├── backend/
│   ├── config/
│   │   └── config.py              # Configuration settings
│   ├── models/
│   │   └── database.py            # Database models and operations
│   ├── routes/
│   │   ├── auth_routes.py         # Authentication endpoints
│   │   ├── org_routes.py          # Organization endpoints
│   │   ├── donation_routes.py     # Donation endpoints
│   │   └── orphan_routes.py       # Orphan & adoption endpoints
│   ├── utils/
│   │   └── auth.py                # Authentication utilities
│   └── app.py                     # Main Flask application
│
├── frontend/
│   ├── templates/
│   │   ├── index.html             # Homepage
│   │   ├── login.html             # Login page
│   │   ├── register.html          # Registration page
│   │   └── organizations.html     # Organizations listing
│   └── static/
│       └── js/
│           ├── main.js             # Common JavaScript
│           └── auth.js             # Authentication JavaScript
│
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## 🔑 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `GET /api/auth/profile` - Get user profile (requires auth)
- `PUT /api/auth/profile` - Update user profile (requires auth)

### Organizations
- `GET /api/organizations/` - Get all verified organizations
- `GET /api/organizations/<id>` - Get organization details
- `POST /api/organizations/` - Create organization (admin)
- `PUT /api/organizations/<id>` - Update organization (admin)
- `PUT /api/organizations/<id>/verify` - Verify organization (super admin)
- `POST /api/organizations/<id>/needs` - Add need (admin)

### Donations
- `POST /api/donations/` - Create donation (requires auth)
- `GET /api/donations/` - Get donations (requires auth)
- `GET /api/donations/<id>` - Get donation details (requires auth)
- `PUT /api/donations/<id>/status` - Update donation status (admin)
- `GET /api/donations/stats` - Get donation statistics (requires auth)

### Orphans
- `GET /api/orphans/` - Get available orphans (public, anonymized)
- `GET /api/orphans/<id>` - Get orphan details (public, anonymized)
- `POST /api/orphans/` - Create orphan profile (admin)
- `GET /api/orphans/<id>/full` - Get full orphan details (admin)
- `PUT /api/orphans/<id>` - Update orphan profile (admin)

### Adoption
- `POST /api/adoption/inquiries` - Submit adoption inquiry (requires auth)
- `GET /api/adoption/inquiries` - Get inquiries (requires auth)
- `PUT /api/adoption/inquiries/<id>/status` - Update inquiry status (admin)
- `GET /api/adoption/process-guide` - Get adoption process guide (public)

## 🔒 Security Features

- **Password Hashing**: All passwords are hashed using bcrypt
- **JWT Authentication**: Secure token-based authentication
- **Role-Based Access Control**: Different permissions for donors, org admins, and super admins
- **Data Anonymization**: Orphan data is anonymized for public viewing
- **Input Validation**: Server-side validation for all inputs
- **HTTPS Ready**: Prepared for SSL/TLS deployment

## 🎨 User Roles

### Donor
- Browse organizations and orphans
- Make donations
- Submit adoption inquiries
- View own donation history

### Organization Admin
- Manage organization profile
- Add/update orphan profiles
- View donations to their organization
- Manage needs list

### Super Admin
- Verify organizations
- Manage all users
- Oversee all donations and inquiries
- Access platform analytics

## 🧪 Testing

### Demo Credentials (Create these users first)

**Donor Account:**
- Email: donor@demo.com
- Password: demo123

**Organization Admin:**
- Email: org@demo.com
- Password: demo123

**Super Admin:**
- Email: admin@demo.com
- Password: demo123

## 📱 Responsive Design

The application is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile phones

## 🌐 Deployment

### Production Checklist

1. **Security**:
   - Change all secret keys in `config.py`
   - Enable HTTPS/SSL
   - Set `DEBUG = False`
   - Use environment variables for sensitive data

2. **Database**:
   - Update MongoDB Atlas network access
   - Set up database backups
   - Enable monitoring

3. **Environment**:
   ```bash
   export FLASK_ENV=production
   export SECRET_KEY=your-production-secret-key
   export JWT_SECRET_KEY=your-jwt-secret-key
   export MONGO_URI=your-production-mongodb-uri
   ```

4. **Hosting Options**:
   - Heroku
   - Google Cloud Platform
   - AWS (Elastic Beanstalk)
   - DigitalOcean
   - PythonAnywhere

## 🤝 Contributing

This is an educational project based on the Hope & Home platform concept. Contributions are welcome:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is created for educational purposes.

## 🙏 Acknowledgments

- Built following the comprehensive project plan for a Donation and Adoption Hub
- Designed with child safety and data privacy as top priorities
- Inspired by the need to connect caring individuals with children in need

## 📞 Support

For issues or questions:
- Check the API health: http://localhost:5000/api/health
- Review console logs for errors
- Ensure MongoDB connection is successful

## 🔮 Future Enhancements

- Payment gateway integration (Stripe/Razorpay)
- Email notifications (SendGrid)
- SMS notifications (Twilio)
- Real-time chat between donors and organizations
- Geolocation services with map integration
- Advanced analytics dashboard
- Mobile app development
- Multi-language support
- Document management system
- Blockchain for donation transparency

---

**Made with ❤️ for children everywhere**
