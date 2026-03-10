# Quick Start Guide - Hope & Home Platform

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies

```bash
pip install flask flask-cors pymongo bcrypt pyjwt werkzeug
```

### Step 2: Configure MongoDB

1. Go to https://www.mongodb.com/cloud/atlas
2. Create a free account and cluster
3. Get your connection string
4. Edit `backend/config/config.py` and update:

```python
MONGO_URI = 'mongodb+srv://YOUR_USERNAME:YOUR_PASSWORD@cluster0.mongodb.net/donation_hub'
```

### Step 3: Run the Application

```bash
python backend/app.py
```

Then open http://localhost:5000 in your browser!

## 📱 Test the Application

### Create Test Users

You can register new users or use the quick login buttons on the login page:

**Donor Account:**
- Register as "Make Donations"
- Browse organizations
- Make donations
- Submit adoption inquiries

**Organization Admin:**
- Register as "Manage an Organization"
- Create organization profile
- Add orphan profiles
- Manage needs

**Super Admin:**
- Register with role = 'super_admin' via API
- Verify organizations
- Manage all content

### Test Features

1. **Browse Organizations**: Visit /organizations.html
2. **View Children**: Visit /orphans.html
3. **Make Donation**: Visit /donate.html (requires login)
4. **Register**: Visit /register.html
5. **Login**: Visit /login.html

## 🔧 Common Issues

### Can't Connect to MongoDB?
- Check your MongoDB Atlas connection string
- Ensure your IP is whitelisted
- Verify username and password are correct

### Port Already in Use?
Change the port in `backend/app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Changed to 5001
```

### Module Not Found?
Install missing dependencies:
```bash
pip install [module-name]
```

## 📚 Learn More

- Full documentation in README.md
- API endpoints in backend/routes/
- Frontend pages in frontend/templates/

## 💡 Next Steps

1. Customize the styling in HTML files
2. Add payment gateway integration
3. Set up email notifications
4. Deploy to production
5. Add more features!

**Happy coding! 🎉**
