from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from backend.config.config import config
from backend.models.database import Database
import os

def create_app(config_name='development'):
    """Application factory"""
    # Calculate absolute paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    static_dir = os.path.join(base_dir, 'frontend', 'static')
    template_dir = os.path.join(base_dir, 'frontend', 'templates')
    
    app = Flask(__name__, 
                static_folder=static_dir,
                template_folder=template_dir)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Enable CORS
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    
    # Initialize database
    try:
        # Create instance directory if it doesn't exist
        instance_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'instance')
        os.makedirs(instance_path, exist_ok=True)
        
        db_path = os.path.join(instance_path, 'donation_hub.db')
        db = Database(db_path)
        app.config['DB'] = db
        print(f"✓ Connected to SQLite database: {db_path}")
    except Exception as e:
        print(f"✗ Failed to connect to database: {e}")

    
    # Register blueprints
    from backend.routes.auth_routes import auth_bp
    from backend.routes.org_routes import org_bp
    from backend.routes.donation_routes import donation_bp
    from backend.routes.orphan_routes import orphan_bp, adoption_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(org_bp)
    app.register_blueprint(donation_bp)
    app.register_blueprint(orphan_bp)
    app.register_blueprint(adoption_bp)
    
    # Serve frontend
    @app.route('/')
    def index():
        return send_from_directory(app.template_folder, 'index.html')
    
    # Serve static files explicitly
    @app.route('/static/<path:filename>')
    def serve_static(filename):
        return send_from_directory(app.static_folder, filename)
    
    @app.route('/<path:path>')
    def serve_page(path):
        # Check if it's an API request - don't serve index.html for API 404s
        if path.startswith('api/'):
            return jsonify({'message': 'API route not found'}), 404
            
        # Check if it's a static file request
        if path.startswith('static/'):
            return send_from_directory(os.path.dirname(app.static_folder), path)
        
        # Check if it's an HTML page
        if path and os.path.exists(os.path.join(app.template_folder, path)):
            return send_from_directory(app.template_folder, path)
        
        # PWA support: serve manifest and service worker from root
        if path == 'manifest.json':
            return send_from_directory(app.static_folder, 'manifest.json')
        if path == 'service-worker.js':
            return send_from_directory(app.static_folder, 'service-worker.js')

        return send_from_directory(app.template_folder, 'index.html')
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'message': 'Resource not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'message': 'Internal server error'}), 500
    
    # Health check endpoint
    @app.route('/api/health')
    def health():
        return jsonify({
            'status': 'healthy',
            'message': 'Hope & Home Platform API is running'
        }), 200
    
    return app

if __name__ == '__main__':
    app = create_app('development')
    print("\n" + "="*60)
    print("  Hope & Home - Donation and Adoption Hub")
    print("="*60)
    print("\n📋 Setup Instructions:")
    print("1. Update MONGO_URI in backend/config/config.py")
    print("2. Install dependencies: pip install flask flask-cors pymongo bcrypt pyjwt")
    print("3. Run the application: python backend/app.py")
    print("\n🌐 Application will be available at: http://localhost:5001")
    print("📚 API Documentation: http://localhost:5001/api/health\n")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5001)
