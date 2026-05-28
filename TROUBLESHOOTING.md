# 🔧 Image Loading Troubleshooting Guide

## Problem: Images Not Showing in Browser

### Quick Fix Commands:

```bash
# 1. Verify images exist
python verify_images.py

# 2. Re-download images if needed
python download_images.py

# 3. Restart Flask application
python backend/app.py
```

---

## Step-by-Step Troubleshooting:

### Step 1: Check if Images Were Downloaded

```bash
python verify_images.py
```

**Expected output:**
```
✓ hero-children.jpg          (150,234 bytes)
✓ donation-hands.jpg         (98,456 bytes)
...
Found: 14/14
```

**If you see missing images:**
```bash
python download_images.py
```

---

### Step 2: Verify Directory Structure

Your directory should look like this:
```
donation-adoption-hub/
├── backend/
├── frontend/
│   ├── static/
│   │   ├── images/          ← Images should be here!
│   │   │   ├── hero-children.jpg
│   │   │   ├── donation-hands.jpg
│   │   │   └── ... (14 images total)
│   │   └── js/
│   └── templates/
```

**Check if images directory exists:**
```bash
ls -la frontend/static/images/
```

**If directory doesn't exist:**
```bash
mkdir -p frontend/static/images
python download_images.py
```

---

### Step 3: Check Flask Application

**Make sure Flask is serving static files:**

1. Start the application:
```bash
python backend/app.py
```

2. Test static file access in browser:
```
http://localhost:5000/static/images/hero-children.jpg
```

**If you see the image:** ✓ Static files are working!
**If you see 404 error:** Continue to Step 4

---

### Step 4: Fix Flask Static File Serving

The updated `backend/app.py` includes proper static file routes.

**Verify these lines exist in backend/app.py:**

```python
# Around line 10
app = Flask(__name__, 
            static_folder='../frontend/static',
            template_folder='../frontend/templates')

# Around line 44
@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory(app.static_folder, filename)
```

---

### Step 5: Clear Browser Cache

Images might be cached. Try:

**Chrome/Edge:**
- Press `Ctrl + Shift + Delete` (Windows) or `Cmd + Shift + Delete` (Mac)
- Select "Cached images and files"
- Click "Clear data"

**Or use Incognito/Private mode:**
- `Ctrl + Shift + N` (Chrome/Edge)
- `Ctrl + Shift + P` (Firefox)

---

### Step 6: Check Browser Console

1. Open browser (Chrome/Firefox)
2. Press `F12` to open Developer Tools
3. Go to "Console" tab
4. Look for errors like:
   - `404 Not Found` - Image path is wrong
   - `net::ERR_FILE_NOT_FOUND` - File doesn't exist
   - `Failed to load resource` - Server issue

---

## Common Issues & Solutions:

### Issue 1: "Failed to download 2 images"

**Solution:**
```bash
# Try downloading again
python download_images.py

# If still fails, manually download from:
# https://picsum.photos/
```

**Alternative manual download:**
```bash
cd frontend/static/images

# Download placeholder images
curl -o hero-children.jpg "https://picsum.photos/1920/1080"
curl -o donation-hands.jpg "https://picsum.photos/800/600"
# ... repeat for all 14 images
```

---

### Issue 2: Images show as broken icons

**Causes:**
- Files didn't download completely
- Files are corrupted
- Wrong file format

**Solution:**
```bash
# Delete and re-download
rm -rf frontend/static/images/*.jpg
python download_images.py
```

---

### Issue 3: Some images load, others don't

**Solution:**
```bash
# Check which images are missing
python verify_images.py

# Re-download only missing ones
python download_images.py
```

---

### Issue 4: Static files return 404

**Possible causes:**
1. Running Flask from wrong directory
2. Static folder configuration incorrect

**Solution:**
```bash
# Make sure you're in project root
cd donation-adoption-hub

# Check current directory
pwd
# Should end with: /donation-adoption-hub

# Restart Flask
python backend/app.py
```

---

### Issue 5: Network errors during download

**If downloads fail due to network issues:**

**Option 1: Use alternative image source**

Edit `download_images.py`, change URLs to:
```python
'hero-children.jpg': 'https://via.placeholder.com/1920x1080',
'donation-hands.jpg': 'https://via.placeholder.com/800x600',
# ... etc
```

**Option 2: Manually download**

Visit these sites and download images:
- https://picsum.photos/
- https://placeholder.com/
- https://unsplash.com/

Save as: `hero-children.jpg`, `donation-hands.jpg`, etc.
Place in: `frontend/static/images/`

---

## Testing Checklist:

- [ ] Images directory exists: `frontend/static/images/`
- [ ] All 14 images downloaded: Run `python verify_images.py`
- [ ] Flask app running: `python backend/app.py`
- [ ] Static URL works: `http://localhost:5000/static/images/hero-children.jpg`
- [ ] Browser cache cleared
- [ ] No console errors in browser (F12)
- [ ] Images show on homepage: `http://localhost:5000/`

---

## Quick Test URLs:

With Flask running, test these in browser:

1. **Homepage:** http://localhost:5000/
2. **Hero image:** http://localhost:5000/static/images/hero-children.jpg
3. **Organizations:** http://localhost:5000/organizations.html
4. **Orphans:** http://localhost:5000/orphans.html
5. **Donate:** http://localhost:5000/donate.html

---

## Still Not Working?

### Create placeholder images manually:

```bash
cd frontend/static/images

# Create simple colored placeholder images (requires ImageMagick)
convert -size 1920x1080 xc:lightblue hero-children.jpg
convert -size 800x600 xc:lightgreen donation-hands.jpg
convert -size 800x600 xc:lightyellow verified-org.jpg
# ... etc
```

### Or use the fallback system:

The website has built-in fallbacks! If images don't load, you'll see:
- Colored gradients
- Font Awesome icons
- Professional appearance maintained

---

## Contact Support:

If issues persist, check:
1. Python version: `python --version` (should be 3.8+)
2. Flask version: `pip show flask`
3. File permissions: `ls -la frontend/static/images/`
4. Port conflicts: Try different port in `app.py`

---

## Pro Tips:

1. **Always run from project root directory**
2. **Restart Flask after any changes**
3. **Clear browser cache regularly during development**
4. **Use Incognito mode to avoid cache issues**
5. **Check Flask console for error messages**

---

**Need more help?** Check the Flask documentation:
https://flask.palletsprojects.com/en/latest/patterns/static-files/
