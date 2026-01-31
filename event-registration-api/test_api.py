"""
Test script for Event Registration API
This script helps test all API endpoints and email functionality
"""

import requests
import json
from datetime import datetime, timedelta

# API Base URL
BASE_URL = "http://localhost:5000"

def print_section(title):
    """Print formatted section header"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def print_response(response):
    """Print formatted API response"""
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")

def test_health_check():
    """Test health check endpoint"""
    print_section("1. Health Check")
    response = requests.get(f"{BASE_URL}/health")
    print_response(response)
    return response.status_code == 200

def test_root_endpoint():
    """Test root endpoint"""
    print_section("2. Root Endpoint (API Info)")
    response = requests.get(f"{BASE_URL}/")
    print_response(response)
    return response.status_code == 200

def test_create_event():
    """Test creating a new event"""
    print_section("3. Create New Event")
    
    # Event 1: Tech Conference
    event_data = {
        "title": "Tech Conference 2026",
        "description": "Annual technology conference featuring latest innovations in AI, Cloud, and Web Development",
        "date": (datetime.now() + timedelta(days=30)).isoformat(),
        "capacity": 100,
        "location": "Convention Center, Mumbai, India"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/events/create",
        json=event_data,
        headers={"Content-Type": "application/json"}
    )
    print_response(response)
    
    if response.status_code == 201:
        return response.json().get('event', {}).get('id')
    return None

def test_create_multiple_events():
    """Create multiple test events"""
    print_section("4. Create Multiple Events")
    
    events = [
        {
            "title": "Python Workshop",
            "description": "Hands-on workshop on Flask API development and best practices",
            "date": (datetime.now() + timedelta(days=15)).isoformat(),
            "capacity": 50,
            "location": "Tech Hub, Bangalore, India"
        },
        {
            "title": "Data Science Meetup",
            "description": "Monthly meetup for data science enthusiasts and professionals",
            "date": (datetime.now() + timedelta(days=7)).isoformat(),
            "capacity": 30,
            "location": "Innovation Center, Pune, India"
        }
    ]
    
    event_ids = []
    for event in events:
        response = requests.post(
            f"{BASE_URL}/api/events/create",
            json=event,
            headers={"Content-Type": "application/json"}
        )
        if response.status_code == 201:
            event_id = response.json().get('event', {}).get('id')
            event_ids.append(event_id)
            print(f"✅ Created: {event['title']} (ID: {event_id})")
        else:
            print(f"❌ Failed to create: {event['title']}")
    
    return event_ids

def test_get_all_events():
    """Test getting all events"""
    print_section("5. Get All Events")
    response = requests.get(f"{BASE_URL}/api/events")
    print_response(response)
    return response.status_code == 200

def test_get_specific_event(event_id):
    """Test getting specific event"""
    print_section(f"6. Get Specific Event (ID: {event_id})")
    response = requests.get(f"{BASE_URL}/api/events/{event_id}")
    print_response(response)
    return response.status_code == 200

def test_register_for_event(event_id, name, email):
    """Test registering for an event"""
    print_section(f"7. Register for Event (ID: {event_id})")
    
    registration_data = {
        "event_id": event_id,
        "name": name,
        "email": email
    }
    
    response = requests.post(
        f"{BASE_URL}/api/events/register",
        json=registration_data,
        headers={"Content-Type": "application/json"}
    )
    print_response(response)
    return response.status_code == 201

def test_duplicate_registration(event_id, name, email):
    """Test duplicate registration prevention"""
    print_section("8. Test Duplicate Registration (Should Fail)")
    
    registration_data = {
        "event_id": event_id,
        "name": name,
        "email": email
    }
    
    response = requests.post(
        f"{BASE_URL}/api/events/register",
        json=registration_data,
        headers={"Content-Type": "application/json"}
    )
    print_response(response)
    print("✅ Duplicate prevention working!" if response.status_code == 400 else "❌ Duplicate prevention failed!")
    return response.status_code == 400

def test_get_registrations(event_id):
    """Test getting all registrations for an event"""
    print_section(f"9. Get Event Registrations (ID: {event_id})")
    response = requests.get(f"{BASE_URL}/api/events/{event_id}/registrations")
    print_response(response)
    return response.status_code == 200

def test_invalid_email():
    """Test invalid email validation"""
    print_section("10. Test Invalid Email (Should Fail)")
    
    registration_data = {
        "event_id": 1,
        "name": "Test User",
        "email": "invalid-email"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/events/register",
        json=registration_data,
        headers={"Content-Type": "application/json"}
    )
    print_response(response)
    print("✅ Email validation working!" if response.status_code == 400 else "❌ Email validation failed!")
    return response.status_code == 400

def run_all_tests():
    """Run all tests"""
    print("\n" + "🧪 "*20)
    print("  EVENT REGISTRATION API - AUTOMATED TESTS")
    print("🧪 "*20)
    
    try:
        # Basic tests
        test_health_check()
        test_root_endpoint()
        
        # Create events
        event_id = test_create_event()
        if not event_id:
            print("\n❌ Failed to create event. Stopping tests.")
            return
        
        test_create_multiple_events()
        test_get_all_events()
        test_get_specific_event(event_id)
        
        # Registration tests
        test_email = "test@example.com"
        test_name = "John Doe"
        
        test_register_for_event(event_id, test_name, test_email)
        test_duplicate_registration(event_id, test_name, test_email)
        test_get_registrations(event_id)
        
        # Validation tests
        test_invalid_email()
        
        print_section("✅ ALL TESTS COMPLETED")
        print("\n📧 Check your email if SendGrid is configured!")
        print("📊 Check the database file: event_registration.db")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Cannot connect to API server")
        print("Make sure the Flask server is running on http://localhost:5000")
        print("Run: python app.py")
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")

if __name__ == "__main__":
    run_all_tests()
