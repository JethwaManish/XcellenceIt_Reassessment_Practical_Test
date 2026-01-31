from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Event(db.Model):
    """Event model representing an event that users can register for"""
    __tablename__ = 'events'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    date = db.Column(db.DateTime, nullable=False)
    capacity = db.Column(db.Integer, nullable=False)
    location = db.Column(db.String(300), nullable=False)
    
    # Relationship with registrations
    registrations = db.relationship('Registration', backref='event', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Event {self.title}>'
    
    def to_dict(self):
        """Convert event to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'date': self.date.isoformat() if self.date else None,
            'capacity': self.capacity,
            'location': self.location,
            'registered_count': len(self.registrations),
            'available_spots': self.capacity - len(self.registrations)
        }
    
    def is_full(self):
        """Check if event has reached capacity"""
        return len(self.registrations) >= self.capacity
    
    def has_available_spots(self):
        """Check if event has available spots"""
        return not self.is_full()


class Registration(db.Model):
    """Registration model representing a user's registration for an event"""
    __tablename__ = 'registrations'
    
    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey('events.id'), nullable=False)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(200), nullable=False)
    registered_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # Email tracking
    confirmation_sent = db.Column(db.Boolean, default=False)
    confirmation_sent_at = db.Column(db.DateTime, nullable=True)
    
    def __repr__(self):
        return f'<Registration {self.name} for Event {self.event_id}>'
    
    def to_dict(self):
        """Convert registration to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'event_id': self.event_id,
            'name': self.name,
            'email': self.email,
            'registered_at': self.registered_at.isoformat() if self.registered_at else None,
            'confirmation_sent': self.confirmation_sent,
            'confirmation_sent_at': self.confirmation_sent_at.isoformat() if self.confirmation_sent_at else None
        }
