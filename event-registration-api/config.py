import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration class"""
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    
    # Database Configuration
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///event_registration.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # SendGrid Configuration
    SENDGRID_API_KEY = os.getenv('SENDGRID_API_KEY')
    SENDER_EMAIL = os.getenv('SENDER_EMAIL')
    SENDER_NAME = os.getenv('SENDER_NAME', 'Event Registration System')
    
    # Application Settings
    MAX_REGISTRATIONS_PER_EVENT = int(os.getenv('MAX_REGISTRATIONS_PER_EVENT', 100))
    ENABLE_EMAIL_NOTIFICATIONS = os.getenv('ENABLE_EMAIL_NOTIFICATIONS', 'True').lower() == 'true'
    
    @staticmethod
    def validate_config():
        """Validate that required configuration is present"""
        errors = []
        
        if not Config.SENDGRID_API_KEY:
            errors.append("SENDGRID_API_KEY is not set in environment variables")
        
        if not Config.SENDER_EMAIL:
            errors.append("SENDER_EMAIL is not set in environment variables")
        
        if errors and Config.ENABLE_EMAIL_NOTIFICATIONS:
            print("⚠️  WARNING: Email notifications are enabled but configuration is incomplete:")
            for error in errors:
                print(f"   - {error}")
            print("   Email functionality will be disabled until these are configured.")
        
        return len(errors) == 0
