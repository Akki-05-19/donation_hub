# Deployment Guide for Hope & Home

This project is a Flask application with a SQLite database. Here is how you can deploy it to the web.

## Option 1: Render (Recommended for Flask)

Render is one of the easiest ways to host a Flask app for free.

### 1. Prepare your Repository
Make sure your project is on GitHub or GitLab.

### 2. Add Gunicorn to Requirements
Render needs a production-grade server like `gunicorn`. Add it to your `requirements.txt`:
```text
gunicorn==21.2.0
```

### 3. Create a New Web Service on Render
1. Log in to [Render](https://render.com/).
2. Click **New** > **Web Service**.
3. Connect your GitHub repository.
4. Use these settings:
   - **Environment**: `Python`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `export PYTHONPATH=. && gunicorn backend.app:app`
   - **Plan**: `Free`

### 4. Database Note (SQLite)
SQLite is a single file (`instance/donation_hub.db`). On free hosting plans like Render, the file system is "ephemeral," meaning any data added will be deleted whenever the server restarts or you redeploy. 

**Solutions:**
- **Persistent Disk**: On Render, you can attach a "Disk" to keep the SQLite file permanent (costs a few dollars).
- **Switch to Managed DB**: Change the configuration in `backend/config/config.py` to use a cloud database like **MongoDB Atlas** (which the code already mentions) or a **Managed PostgreSQL**.

---

## Option 2: Accessing "Offline" (Local Network)

You can access the website from other devices (phones, tablets, other laptops) in your house without deploying to the internet.

1. **Find your Local IP**:
   - On Mac: System Settings > Network > Wi-Fi > Details (e.g., `192.168.1.15`).
2. **Run the Server**:
   The server is already configured to run on `0.0.0.0`, which means it listens on your local network.
3. **Connect**:
   On your phone's browser, type `http://192.168.1.15:5001`.

---

## Option 3: Manual VPS (DigitalOcean / Linode)

If you want full control:
1. Rent a Linux VPS.
2. Install Python, Nginx, and Gunicorn.
3. Use Nginx as a reverse proxy to point your domain name to the Flask app.
