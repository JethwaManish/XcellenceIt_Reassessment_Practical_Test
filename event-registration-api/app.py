from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from models import db
from routes import events_bp
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def create_app():
    """Application factory pattern"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(Config)
    
    # Validate configuration
    Config.validate_config()
    
    # Enable CORS for all routes
    CORS(app)
    
    # Initialize database
    db.init_app(app)
    
    # Register blueprints
    app.register_blueprint(events_bp)
    
    # Create database tables
    with app.app_context():
        db.create_all()
        logger.info("✅ Database tables created successfully")
    
    # Root endpoint
    @app.route('/')
    def index():
        return jsonify({
            'message': 'Event Registration API',
            'version': '1.0.0',
            'status': 'running',
            'endpoints': {
                'events': {
                    'GET /api/events': 'Get all events',
                    'GET /api/events/<id>': 'Get specific event',
                    'POST /api/events/create': 'Create new event',
                    'POST /api/events/register': 'Register for event',
                    'GET /api/events/<id>/registrations': 'Get event registrations'
                }
            }
        })
    
    # Health check endpoint
    @app.route('/health')
    def health():
        return jsonify({
            'status': 'healthy',
            'database': 'connected',
            'email_service': Config.ENABLE_EMAIL_NOTIFICATIONS and Config.SENDGRID_API_KEY is not None
        })
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'success': False,
            'message': 'Endpoint not found',
            'error': 'NOT_FOUND'
        }), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        logger.error(f"Internal server error: {str(error)}")
        return jsonify({
            'success': False,
            'message': 'Internal server error',
            'error': 'INTERNAL_SERVER_ERROR'
        }), 500
    
    return app


if __name__ == '__main__':
    app = create_app()
    
    print("\n" + "="*60)
    print("🚀 Event Registration API Server Starting...")
    print("="*60)
    print(f"📍 Server: http://localhost:5000")
    print(f"📚 API Docs: http://localhost:5000/")
    print(f"💚 Health Check: http://localhost:5000/health")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
