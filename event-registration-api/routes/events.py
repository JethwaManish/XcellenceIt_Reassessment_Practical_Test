from flask import Blueprint, request, jsonify
from models import db, Event, Registration
from services import EmailService
from datetime import datetime
from email_validator import validate_email, EmailNotValidError
import logging

# Configure logging
logger = logging.getLogger(__name__)

# Create blueprint
events_bp = Blueprint('events', __name__, url_prefix='/api/events')

# Initialize email service
email_service = EmailService()


@events_bp.route('/', methods=['GET'])
def get_all_events():
    """
    Get all available events
    
    Returns:
        JSON: List of all events with registration counts
    """
    try:
        events = Event.query.all()
        return jsonify({
            'success': True,
            'count': len(events),
            'events': [event.to_dict() for event in events]
        }), 200
    except Exception as e:
        logger.error(f"Error fetching events: {str(e)}")
        return jsonify({
            'success': False,
            'message': 'Failed to fetch events',
            'error': str(e)
        }), 500


@events_bp.route('/<int:event_id>', methods=['GET'])
def get_event(event_id):
    """
    Get specific event details
    
    Args:
        event_id: Event ID
        
    Returns:
        JSON: Event details
    """
    try:
        event = Event.query.get(event_id)
        
        if not event:
            return jsonify({
                'success': False,
                'message': f'Event with ID {event_id} not found'
            }), 404
        
        return jsonify({
            'success': True,
            'event': event.to_dict()
        }), 200
        
    except Exception as e:
        logger.error(f"Error fetching event {event_id}: {str(e)}")
        return jsonify({
            'success': False,
            'message': 'Failed to fetch event',
            'error': str(e)
        }), 500


@events_bp.route('/register', methods=['POST'])
def register_for_event():
    """
    Register a user for an event
    
    Expected JSON payload:
    {
        "event_id": 1,
        "name": "John Doe",
        "email": "john@example.com"
    }
    
    Returns:
        JSON: Registration confirmation with email status
    """
    try:
        # Get request data
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['event_id', 'name', 'email']
        missing_fields = [field for field in required_fields if field not in data or not data[field]]
        
        if missing_fields:
            return jsonify({
                'success': False,
                'message': f'Missing required fields: {", ".join(missing_fields)}'
            }), 400
        
        event_id = data['event_id']
        name = data['name'].strip()
        email = data['email'].strip().lower()
        
        # Validate email format
        try:
            email_info = validate_email(email, check_deliverability=False)
            email = email_info.normalized
        except EmailNotValidError as e:
            return jsonify({
                'success': False,
                'message': f'Invalid email address: {str(e)}'
            }), 400
        
        # Check if event exists
        event = Event.query.get(event_id)
        if not event:
            return jsonify({
                'success': False,
                'message': f'Event with ID {event_id} not found'
            }), 404
        
        # Business Rule 3: Registration for past events is not allowed
        current_time = datetime.utcnow()
        if event.date < current_time:
            return jsonify({
                'success': False,
                'message': 'Cannot register for past events. This event has already occurred.',
                'event': event.to_dict()
            }), 400
        
        # Business Rule 1: Event capacity cannot be exceeded
        if event.is_full():
            return jsonify({
                'success': False,
                'message': 'Event is full. No more registrations accepted.',
                'event': event.to_dict()
            }), 400
        
        # Business Rule 2: Same email cannot register twice for the same event
        existing_registration = Registration.query.filter_by(
            event_id=event_id,
            email=email
        ).first()
        
        if existing_registration:
            return jsonify({
                'success': False,
                'message': 'You are already registered for this event',
                'registration': existing_registration.to_dict()
            }), 400
        
        # Create new registration
        registration = Registration(
            event_id=event_id,
            name=name,
            email=email,
            registered_at=datetime.utcnow()
        )
        
        # Save to database
        db.session.add(registration)
        db.session.commit()
        
        logger.info(f"✅ Registration created: {name} ({email}) for event '{event.title}'")
        
        # Send confirmation email
        email_result = email_service.send_confirmation_email(registration, event)
        
        # Update registration with email status
        if email_result['success']:
            registration.confirmation_sent = True
            registration.confirmation_sent_at = datetime.utcnow()
            db.session.commit()
            logger.info(f"✅ Confirmation email sent to {email}")
        else:
            logger.warning(f"⚠️  Registration successful but email failed: {email_result['message']}")
        
        # Return success response
        return jsonify({
            'success': True,
            'message': 'Registration successful',
            'registration': registration.to_dict(),
            'event': event.to_dict(),
            'email_sent': email_result['success'],
            'email_message': email_result['message']
        }), 201
        
    except Exception as e:
        db.session.rollback()
        logger.error(f"❌ Registration failed: {str(e)}")
        return jsonify({
            'success': False,
            'message': 'Registration failed',
            'error': str(e)
        }), 500


@events_bp.route('/<int:event_id>/registrations', methods=['GET'])
def get_event_registrations(event_id):
    """
    Get all registrations for a specific event (Admin endpoint)
    
    Args:
        event_id: Event ID
        
    Returns:
        JSON: List of all registrations for the event
    """
    try:
        event = Event.query.get(event_id)
        
        if not event:
            return jsonify({
                'success': False,
                'message': f'Event with ID {event_id} not found'
            }), 404
        
        registrations = Registration.query.filter_by(event_id=event_id).all()
        
        return jsonify({
            'success': True,
            'event': event.to_dict(),
            'count': len(registrations),
            'registrations': [reg.to_dict() for reg in registrations]
        }), 200
        
    except Exception as e:
        logger.error(f"Error fetching registrations for event {event_id}: {str(e)}")
        return jsonify({
            'success': False,
            'message': 'Failed to fetch registrations',
            'error': str(e)
        }), 500


@events_bp.route('/create', methods=['POST'])
def create_event():
    """
    Create a new event (Admin endpoint)
    
    Expected JSON payload:
    {
        "title": "Tech Conference 2026",
        "description": "Annual technology conference",
        "date": "2026-03-15T10:00:00",
        "capacity": 100,
        "location": "Convention Center, New York"
    }
    
    Returns:
        JSON: Created event details
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['title', 'date', 'capacity', 'location']
        missing_fields = [field for field in required_fields if field not in data or not data[field]]
        
        if missing_fields:
            return jsonify({
                'success': False,
                'message': f'Missing required fields: {", ".join(missing_fields)}'
            }), 400
        
        # Parse date
        try:
            event_date = datetime.fromisoformat(data['date'].replace('Z', '+00:00'))
        except ValueError:
            return jsonify({
                'success': False,
                'message': 'Invalid date format. Use ISO format (YYYY-MM-DDTHH:MM:SS)'
            }), 400
        
        # Validate capacity
        try:
            capacity = int(data['capacity'])
            if capacity <= 0:
                raise ValueError("Capacity must be positive")
        except ValueError as e:
            return jsonify({
                'success': False,
                'message': f'Invalid capacity: {str(e)}'
            }), 400
        
        # Create new event
        event = Event(
            title=data['title'].strip(),
            description=data.get('description', '').strip(),
            date=event_date,
            capacity=capacity,
            location=data['location'].strip()
        )
        
        db.session.add(event)
        db.session.commit()
        
        logger.info(f"✅ Event created: {event.title} (ID: {event.id})")
        
        return jsonify({
            'success': True,
            'message': 'Event created successfully',
            'event': event.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        logger.error(f"❌ Event creation failed: {str(e)}")
        return jsonify({
            'success': False,
            'message': 'Failed to create event',
            'error': str(e)
        }), 500


@events_bp.route('/<int:event_id>', methods=['DELETE'])
def delete_event(event_id):
    """
    Delete an event (Admin endpoint)
    
    Args:
        event_id: Event ID
        
    Returns:
        JSON: Deletion confirmation
    """
    try:
        event = Event.query.get(event_id)
        
        if not event:
            return jsonify({
                'success': False,
                'message': f'Event with ID {event_id} not found'
            }), 404
        
        # Business Rule 4: Event cannot be deleted if registrations exist
        registration_count = len(event.registrations)
        
        if registration_count > 0:
            return jsonify({
                'success': False,
                'message': f'Cannot delete event. {registration_count} registration(s) exist for this event.',
                'event': event.to_dict(),
                'registration_count': registration_count,
                'suggestion': 'Please cancel all registrations before deleting the event.'
            }), 400
        
        # Store event details before deletion
        event_title = event.title
        
        # Delete event (no registrations exist)
        db.session.delete(event)
        db.session.commit()
        
        logger.info(f"✅ Event deleted: {event_title} (ID: {event_id})")
        
        return jsonify({
            'success': True,
            'message': f'Event "{event_title}" deleted successfully'
        }), 200
        
    except Exception as e:
        db.session.rollback()
        logger.error(f"❌ Event deletion failed: {str(e)}")
        return jsonify({
            'success': False,
            'message': 'Failed to delete event',
            'error': str(e)
        }), 500


@events_bp.route('/registrations/<int:registration_id>', methods=['DELETE'])
def cancel_registration(registration_id):
    """
    Cancel a registration
    
    Args:
        registration_id: Registration ID
        
    Returns:
        JSON: Cancellation confirmation
    """
    try:
        registration = Registration.query.get(registration_id)
        
        if not registration:
            return jsonify({
                'success': False,
                'message': f'Registration with ID {registration_id} not found'
            }), 404
        
        # Get event details before deletion
        event = Event.query.get(registration.event_id)
        attendee_name = registration.name
        attendee_email = registration.email
        
        # Delete registration
        db.session.delete(registration)
        db.session.commit()
        
        logger.info(f"✅ Registration cancelled: {attendee_name} ({attendee_email}) for event '{event.title if event else 'Unknown'}'")
        
        return jsonify({
            'success': True,
            'message': f'Registration for {attendee_name} cancelled successfully',
            'event': event.to_dict() if event else None
        }), 200
        
    except Exception as e:
        db.session.rollback()
        logger.error(f"❌ Registration cancellation failed: {str(e)}")
        return jsonify({
            'success': False,
            'message': 'Failed to cancel registration',
            'error': str(e)
        }), 500
