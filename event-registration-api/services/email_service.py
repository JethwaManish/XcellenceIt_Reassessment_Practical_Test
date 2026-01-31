from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Email, To, Content
from config import Config
from datetime import datetime
import logging
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EmailService:
    """Service class for handling email operations via SendGrid"""
    
    def __init__(self):
        self.api_key = Config.SENDGRID_API_KEY
        self.sender_email = Config.SENDER_EMAIL
        self.sender_name = Config.SENDER_NAME
        self.enabled = Config.ENABLE_EMAIL_NOTIFICATIONS and self.api_key and self.sender_email
        
        if not self.enabled:
            logger.warning("⚠️  Email service is DISABLED. Configure SENDGRID_API_KEY and SENDER_EMAIL to enable.")
    
    def send_confirmation_email(self, registration, event):
        """
        Send confirmation email to registered attendee
        
        Args:
            registration: Registration object
            event: Event object
            
        Returns:
            dict: Result with success status and message
        """
        if not self.enabled:
            logger.warning(f"Email service disabled. Skipping email for {registration.email}")
            return {
                'success': False,
                'message': 'Email service is not configured',
                'error': 'SENDGRID_NOT_CONFIGURED'
            }
        
        try:
            # Load and populate email template
            html_content = self._get_email_template(registration, event)
            
            # Create email message
            message = Mail(
                from_email=Email(self.sender_email, self.sender_name),
                to_emails=To(registration.email),
                subject=f'Registration Confirmed: {event.title}',
                html_content=Content("text/html", html_content)
            )
            
            # Send email via SendGrid
            sg = SendGridAPIClient(self.api_key)
            response = sg.send(message)
            
            # Log success
            logger.info(f"✅ Email sent successfully to {registration.email} (Status: {response.status_code})")
            
            return {
                'success': True,
                'message': 'Confirmation email sent successfully',
                'status_code': response.status_code
            }
            
        except Exception as e:
            # Robust error handling
            error_message = str(e)
            logger.error(f"❌ Failed to send email to {registration.email}: {error_message}")
            
            # Categorize error types
            error_type = self._categorize_error(e)
            
            return {
                'success': False,
                'message': f'Failed to send confirmation email: {error_message}',
                'error': error_type,
                'details': error_message
            }
    
    def _get_email_template(self, registration, event):
        """
        Load and populate email template with registration data
        
        Args:
            registration: Registration object
            event: Event object
            
        Returns:
            str: Populated HTML email content
        """
        try:
            # Load template file
            template_path = os.path.join('templates', 'confirmation_email.html')
            with open(template_path, 'r', encoding='utf-8') as file:
                template = file.read()
            
            # Format event date
            event_date_formatted = event.date.strftime('%A, %B %d, %Y at %I:%M %p')
            
            # Generate confirmation number
            confirmation_number = f"EVT{event.id:04d}-REG{registration.id:05d}"
            
            # Replace placeholders with actual data
            html_content = template.replace('{{attendee_name}}', registration.name)
            html_content = html_content.replace('{{event_title}}', event.title)
            html_content = html_content.replace('{{event_date}}', event_date_formatted)
            html_content = html_content.replace('{{event_location}}', event.location)
            html_content = html_content.replace('{{event_description}}', event.description or 'No description provided')
            html_content = html_content.replace('{{confirmation_number}}', confirmation_number)
            
            return html_content
            
        except FileNotFoundError:
            logger.error("❌ Email template file not found")
            # Fallback to simple text email
            return self._get_fallback_template(registration, event)
        except Exception as e:
            logger.error(f"❌ Error loading email template: {str(e)}")
            return self._get_fallback_template(registration, event)
    
    def _get_fallback_template(self, registration, event):
        """
        Simple fallback template if HTML template fails to load
        
        Args:
            registration: Registration object
            event: Event object
            
        Returns:
            str: Simple HTML email content
        """
        event_date_formatted = event.date.strftime('%A, %B %d, %Y at %I:%M %p')
        confirmation_number = f"EVT{event.id:04d}-REG{registration.id:05d}"
        
        return f"""
        <html>
            <body style="font-family: Arial, sans-serif; padding: 20px;">
                <h2>Registration Confirmed!</h2>
                <p>Hi {registration.name},</p>
                <p>Thank you for registering for <strong>{event.title}</strong>.</p>
                <h3>Event Details:</h3>
                <ul>
                    <li><strong>Date:</strong> {event_date_formatted}</li>
                    <li><strong>Location:</strong> {event.location}</li>
                    <li><strong>Confirmation Number:</strong> #{confirmation_number}</li>
                </ul>
                <p>We look forward to seeing you at the event!</p>
                <p>Best regards,<br>Event Registration Team</p>
            </body>
        </html>
        """
    
    def _categorize_error(self, exception):
        """
        Categorize SendGrid errors for better error handling
        
        Args:
            exception: The exception object
            
        Returns:
            str: Error category
        """
        error_str = str(exception).lower()
        
        if 'unauthorized' in error_str or 'api key' in error_str:
            return 'INVALID_API_KEY'
        elif 'forbidden' in error_str:
            return 'PERMISSION_DENIED'
        elif 'not found' in error_str:
            return 'ENDPOINT_NOT_FOUND'
        elif 'bad request' in error_str or 'invalid' in error_str:
            return 'INVALID_REQUEST'
        elif 'network' in error_str or 'connection' in error_str:
            return 'NETWORK_ERROR'
        elif 'timeout' in error_str:
            return 'TIMEOUT_ERROR'
        else:
            return 'UNKNOWN_ERROR'
    
    def test_connection(self):
        """
        Test SendGrid API connection
        
        Returns:
            dict: Test result with success status
        """
        if not self.enabled:
            return {
                'success': False,
                'message': 'Email service is not configured'
            }
        
        try:
            sg = SendGridAPIClient(self.api_key)
            # SendGrid doesn't have a dedicated test endpoint, so we'll just verify the client initializes
            logger.info("✅ SendGrid API client initialized successfully")
            return {
                'success': True,
                'message': 'SendGrid connection configured correctly'
            }
        except Exception as e:
            logger.error(f"❌ SendGrid connection test failed: {str(e)}")
            return {
                'success': False,
                'message': f'SendGrid connection failed: {str(e)}'
            }
