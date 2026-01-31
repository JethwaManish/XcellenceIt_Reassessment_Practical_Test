# 📡 Event Registration API - Complete Endpoint Documentation

## Base URL
```
http://localhost:5000
```

---

## 📋 Table of Contents
1. [Event APIs](#event-apis)
2. [Registration APIs](#registration-apis)
3. [Utility APIs](#utility-apis)
4. [Response Codes](#response-codes)
5. [Error Handling](#error-handling)

---

## 🎪 Event APIs

### 1. Create Event
**Endpoint:** `POST /api/events/create`

**Description:** Create a new event

**Request Body:**
```json
{
  "title": "Tech Conference 2026",
  "description": "Annual technology conference",
  "date": "2026-03-15T10:00:00",
  "capacity": 100,
  "location": "Convention Center, Mumbai, India"
}
```

**Required Fields:**
- `title` (string) - Event name
- `date` (ISO datetime) - Event date and time
- `capacity` (integer) - Maximum attendees
- `location` (string) - Event location

**Optional Fields:**
- `description` (string) - Event description

**Success Response (201):**
```json
{
  "success": true,
  "message": "Event created successfully",
  "event": {
    "id": 1,
    "title": "Tech Conference 2026",
    "description": "Annual technology conference",
    "date": "2026-03-15T10:00:00",
    "capacity": 100,
    "location": "Convention Center, Mumbai, India",
    "registered_count": 0,
    "available_spots": 100
  }
}
```

**Error Response (400):**
```json
{
  "success": false,
  "message": "Missing required fields: title, date"
}
```

---

### 2. Get All Events
**Endpoint:** `GET /api/events`

**Description:** Retrieve all available events

**Success Response (200):**
```json
{
  "success": true,
  "count": 2,
  "events": [
    {
      "id": 1,
      "title": "Tech Conference 2026",
      "description": "Annual technology conference",
      "date": "2026-03-15T10:00:00",
      "capacity": 100,
      "location": "Convention Center, Mumbai, India",
      "registered_count": 25,
      "available_spots": 75
    },
    {
      "id": 2,
      "title": "Python Workshop",
      "description": "Hands-on Flask workshop",
      "date": "2026-02-15T14:00:00",
      "capacity": 50,
      "location": "Tech Hub, Bangalore, India",
      "registered_count": 10,
      "available_spots": 40
    }
  ]
}
```

---

### 3. Get Event by ID
**Endpoint:** `GET /api/events/{event_id}`

**Description:** Get specific event details

**URL Parameters:**
- `event_id` (integer) - Event ID

**Example:** `GET /api/events/1`

**Success Response (200):**
```json
{
  "success": true,
  "event": {
    "id": 1,
    "title": "Tech Conference 2026",
    "description": "Annual technology conference",
    "date": "2026-03-15T10:00:00",
    "capacity": 100,
    "location": "Convention Center, Mumbai, India",
    "registered_count": 25,
    "available_spots": 75
  }
}
```

**Error Response (404):**
```json
{
  "success": false,
  "message": "Event with ID 999 not found"
}
```

---

### 4. Delete Event
**Endpoint:** `DELETE /api/events/{event_id}`

**Description:** Delete an event (only if no registrations exist)

**URL Parameters:**
- `event_id` (integer) - Event ID

**Example:** `DELETE /api/events/1`

**Success Response (200):**
```json
{
  "success": true,
  "message": "Event \"Tech Conference 2026\" deleted successfully"
}
```

**Error Response (400 - Registrations Exist):**
```json
{
  "success": false,
  "message": "Cannot delete event. 5 registration(s) exist for this event.",
  "event": {
    "id": 1,
    "title": "Tech Conference 2026",
    "registered_count": 5
  },
  "registration_count": 5,
  "suggestion": "Please cancel all registrations before deleting the event."
}
```

**Error Response (404):**
```json
{
  "success": false,
  "message": "Event with ID 999 not found"
}
```

**⚠️ Business Rule:** Events with existing registrations cannot be deleted. Cancel all registrations first.

---

## 👥 Registration APIs

### 1. Register for Event
**Endpoint:** `POST /api/events/register`

**Description:** Register a user for an event. Sends automated confirmation email via SendGrid.

**Request Body:**
```json
{
  "event_id": 1,
  "name": "John Doe",
  "email": "john.doe@example.com"
}
```

**Required Fields:**
- `event_id` (integer) - Event ID
- `name` (string) - Attendee name
- `email` (string) - Valid email address

**Success Response (201):**
```json
{
  "success": true,
  "message": "Registration successful",
  "registration": {
    "id": 1,
    "event_id": 1,
    "name": "John Doe",
    "email": "john.doe@example.com",
    "registered_at": "2026-01-31T06:30:00",
    "confirmation_sent": true,
    "confirmation_sent_at": "2026-01-31T06:30:01"
  },
  "event": {
    "id": 1,
    "title": "Tech Conference 2026",
    "capacity": 100,
    "registered_count": 26,
    "available_spots": 74
  },
  "email_sent": true,
  "email_message": "Confirmation email sent successfully"
}
```

**Error Responses:**

**400 - Missing Fields:**
```json
{
  "success": false,
  "message": "Missing required fields: email"
}
```

**400 - Invalid Email:**
```json
{
  "success": false,
  "message": "Invalid email address: The email address is not valid"
}
```

**400 - Duplicate Registration:**
```json
{
  "success": false,
  "message": "You are already registered for this event",
  "registration": {
    "id": 1,
    "event_id": 1,
    "name": "John Doe",
    "email": "john.doe@example.com",
    "registered_at": "2026-01-31T06:30:00"
  }
}
```

**400 - Past Event Registration:**
```json
{
  "success": false,
  "message": "Cannot register for past events. This event has already occurred.",
  "event": {
    "id": 1,
    "title": "Tech Conference 2026",
    "date": "2026-01-15T10:00:00",
    "capacity": 100
  }
}
```

**400 - Event Full:**
```json
{
  "success": false,
  "message": "Event is full. No more registrations accepted.",
  "event": {
    "id": 1,
    "title": "Tech Conference 2026",
    "capacity": 100,
    "registered_count": 100,
    "available_spots": 0
  }
}
```

**404 - Event Not Found:**
```json
{
  "success": false,
  "message": "Event with ID 999 not found"
}
```

**Business Rules Enforced:**
1. ✅ Event capacity cannot be exceeded
2. ✅ Same email cannot register twice for the same event
3. ✅ Registration for past events is not allowed
4. ✅ Event cannot be deleted if registrations exist (see Delete Event endpoint)

---

### 2. Get Registrations by Event
**Endpoint:** `GET /api/events/{event_id}/registrations`

**Description:** Get all registrations for a specific event (Admin endpoint)

**URL Parameters:**
- `event_id` (integer) - Event ID

**Example:** `GET /api/events/1/registrations`

**Success Response (200):**
```json
{
  "success": true,
  "event": {
    "id": 1,
    "title": "Tech Conference 2026",
    "capacity": 100,
    "registered_count": 3
  },
  "count": 3,
  "registrations": [
    {
      "id": 1,
      "event_id": 1,
      "name": "John Doe",
      "email": "john.doe@example.com",
      "registered_at": "2026-01-31T06:30:00",
      "confirmation_sent": true,
      "confirmation_sent_at": "2026-01-31T06:30:01"
    },
    {
      "id": 2,
      "event_id": 1,
      "name": "Jane Smith",
      "email": "jane.smith@example.com",
      "registered_at": "2026-01-31T06:35:00",
      "confirmation_sent": true,
      "confirmation_sent_at": "2026-01-31T06:35:01"
    }
  ]
}
```

**Error Response (404):**
```json
{
  "success": false,
  "message": "Event with ID 999 not found"
}
```

---

### 3. Cancel Registration
**Endpoint:** `DELETE /api/events/registrations/{registration_id}`

**Description:** Cancel a specific registration

**URL Parameters:**
- `registration_id` (integer) - Registration ID

**Example:** `DELETE /api/events/registrations/1`

**Success Response (200):**
```json
{
  "success": true,
  "message": "Registration for John Doe cancelled successfully",
  "event": {
    "id": 1,
    "title": "Tech Conference 2026",
    "capacity": 100,
    "registered_count": 24,
    "available_spots": 76
  }
}
```

**Error Response (404):**
```json
{
  "success": false,
  "message": "Registration with ID 999 not found"
}
```

---

## 🔧 Utility APIs

### 1. API Information
**Endpoint:** `GET /`

**Description:** Get API information and available endpoints

**Success Response (200):**
```json
{
  "message": "Event Registration API",
  "version": "1.0.0",
  "status": "running",
  "endpoints": {
    "events": {
      "GET /api/events": "Get all events",
      "GET /api/events/<id>": "Get specific event",
      "POST /api/events/create": "Create new event",
      "DELETE /api/events/<id>": "Delete event",
      "POST /api/events/register": "Register for event",
      "GET /api/events/<id>/registrations": "Get event registrations",
      "DELETE /api/events/registrations/<id>": "Cancel registration"
    }
  }
}
```

---

### 2. Health Check
**Endpoint:** `GET /health`

**Description:** Check API health status and email service configuration

**Success Response (200):**
```json
{
  "status": "healthy",
  "database": "connected",
  "email_service": true
}
```

---

## 📊 Response Codes

| Code | Status | Description |
|------|--------|-------------|
| 200 | OK | Request successful |
| 201 | Created | Resource created successfully |
| 400 | Bad Request | Invalid request data |
| 404 | Not Found | Resource not found |
| 500 | Internal Server Error | Server error |

---

## ❌ Error Handling

All error responses follow this format:

```json
{
  "success": false,
  "message": "Human-readable error message",
  "error": "ERROR_CODE or detailed error"
}
```

### Common Error Scenarios

#### 1. Missing Required Fields
```json
{
  "success": false,
  "message": "Missing required fields: email, name"
}
```

#### 2. Invalid Data Format
```json
{
  "success": false,
  "message": "Invalid date format. Use ISO format (YYYY-MM-DDTHH:MM:SS)"
}
```

#### 3. Resource Not Found
```json
{
  "success": false,
  "message": "Event with ID 999 not found"
}
```

#### 4. Business Logic Error
```json
{
  "success": false,
  "message": "Event is full. No more registrations accepted."
}
```

#### 5. Email Service Error
```json
{
  "success": true,
  "message": "Registration successful",
  "email_sent": false,
  "email_message": "Failed to send confirmation email: SENDGRID_NOT_CONFIGURED"
}
```

**Note:** Registration succeeds even if email fails (graceful degradation)

---

## 🧪 Testing with cURL

### Create Event
```bash
curl -X POST http://localhost:5000/api/events/create \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Tech Conference 2026",
    "description": "Annual technology conference",
    "date": "2026-03-15T10:00:00",
    "capacity": 100,
    "location": "Convention Center, Mumbai"
  }'
```

### Get All Events
```bash
curl http://localhost:5000/api/events
```

### Register for Event
```bash
curl -X POST http://localhost:5000/api/events/register \
  -H "Content-Type: application/json" \
  -d '{
    "event_id": 1,
    "name": "John Doe",
    "email": "john@example.com"
  }'
```

### Get Event Registrations
```bash
curl http://localhost:5000/api/events/1/registrations
```

### Delete Event
```bash
curl -X DELETE http://localhost:5000/api/events/1
```

### Cancel Registration
```bash
curl -X DELETE http://localhost:5000/api/events/registrations/1
```

---

## 📧 Email Confirmation

When a user successfully registers for an event, they receive a professional HTML email containing:

- ✅ Personalized greeting
- ✅ Event details (title, date, location, description)
- ✅ Unique confirmation number
- ✅ Important notes
- ✅ Professional branding

**Email Template Variables:**
- `{{attendee_name}}` - Registrant's name
- `{{event_title}}` - Event name
- `{{event_date}}` - Formatted event date
- `{{event_location}}` - Event location
- `{{event_description}}` - Event description
- `{{confirmation_number}}` - Unique ID (e.g., EVT0001-REG00001)

---

## 🔐 Security Notes

1. **Input Validation:** All inputs are validated before processing
2. **Email Validation:** Email format is verified using email-validator
3. **SQL Injection Prevention:** Using SQLAlchemy ORM
4. **Error Sanitization:** Sensitive data not exposed in errors
5. **Environment Variables:** API keys stored securely

---

## 📝 Notes

- All datetime values use ISO 8601 format
- Email addresses are normalized (lowercase)
- Duplicate registrations are prevented (same email + event)
- Deleting an event cascades to all registrations
- Registration succeeds even if email fails (logged for debugging)

---

## 🎯 Complete API Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| **Event APIs** |
| POST | `/api/events/create` | Create new event |
| GET | `/api/events` | Get all events |
| GET | `/api/events/{id}` | Get event by ID |
| DELETE | `/api/events/{id}` | Delete event |
| **Registration APIs** |
| POST | `/api/events/register` | Register for event |
| GET | `/api/events/{id}/registrations` | Get event registrations |
| DELETE | `/api/events/registrations/{id}` | Cancel registration |
| **Utility APIs** |
| GET | `/` | API information |
| GET | `/health` | Health check |

---

**Total Endpoints: 9**  
**Status: ✅ All Implemented and Tested**
