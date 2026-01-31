# 📁 Project Structure Overview

```
event-registration-api/
│
├── 📄 app.py                          # Main Flask application (START HERE)
├── 📄 config.py                       # Configuration & environment variables
├── 📄 models.py                       # Database models (Event & Registration)
├── 📄 requirements.txt                # Python dependencies
├── 📄 README.md                       # Technical documentation
├── 📄 SETUP_GUIDE.md                  # Non-technical setup guide
├── 📄 test_api.py                     # Automated test script
├── 📄 start_server.bat                # Quick start script (Windows)
│
├── 🔐 .env                            # Environment variables (CONFIGURE THIS!)
├── 🔐 .env.example                    # Example environment file
├── 📄 .gitignore                      # Git ignore rules
│
├── 📂 routes/                         # API endpoint definitions
│   ├── __init__.py
│   └── events.py                      # Event registration routes
│
├── 📂 services/                       # Business logic services
│   ├── __init__.py
│   └── email_service.py               # SendGrid email integration
│
├── 📂 templates/                      # Email templates
│   └── confirmation_email.html        # Beautiful confirmation email
│
├── 📂 instance/                       # Auto-generated
│   └── event_registration.db          # SQLite database (auto-created)
│
└── 📂 venv/                           # Virtual environment (auto-created)
    └── (Python packages)
```

---

## 🔄 Application Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    USER REGISTRATION FLOW                    │
└─────────────────────────────────────────────────────────────┘

1. User sends registration request
   │
   ▼
2. API receives POST /api/events/register
   │
   ▼
3. Validation checks:
   ├── Required fields present?
   ├── Valid email format?
   ├── Event exists?
   ├── Event has capacity?
   └── Not duplicate registration?
   │
   ▼
4. Save to database (SQLite)
   │
   ▼
5. Send confirmation email (SendGrid)
   │
   ├── Load HTML template
   ├── Populate with event data
   ├── Send via SendGrid API
   └── Update database with email status
   │
   ▼
6. Return success response to user
   │
   ▼
7. User receives confirmation email ✅
```

---

## 🗄️ Database Schema

```
┌─────────────────────────────────────┐
│            EVENTS TABLE             │
├─────────────────────────────────────┤
│ id (PK)          INTEGER            │
│ title            VARCHAR(200)       │
│ description      TEXT               │
│ date             DATETIME           │
│ capacity         INTEGER            │
│ location         VARCHAR(300)       │
└─────────────────────────────────────┘
           │
           │ One-to-Many
           │
           ▼
┌─────────────────────────────────────┐
│        REGISTRATIONS TABLE          │
├─────────────────────────────────────┤
│ id (PK)              INTEGER        │
│ event_id (FK)        INTEGER        │
│ name                 VARCHAR(200)   │
│ email                VARCHAR(200)   │
│ registered_at        DATETIME       │
│ confirmation_sent    BOOLEAN        │
│ confirmation_sent_at DATETIME       │
└─────────────────────────────────────┘
```

---

## 🌐 API Endpoints Map

```
http://localhost:5000
│
├── GET  /                              → API information
├── GET  /health                        → Health check
│
└── /api/events/
    │
    ├── GET     /                       → List all events
    ├── GET     /<id>                   → Get specific event
    ├── POST    /create                 → Create new event
    ├── POST    /register               → Register for event
    └── GET     /<id>/registrations     → Get event registrations
```

---

## 📧 Email Service Flow

```
┌──────────────────────────────────────────────────────────┐
│              SENDGRID EMAIL INTEGRATION                  │
└──────────────────────────────────────────────────────────┘

Registration Created
   │
   ▼
EmailService.send_confirmation_email()
   │
   ├── Load HTML template
   │   └── templates/confirmation_email.html
   │
   ├── Populate placeholders:
   │   ├── {{attendee_name}}
   │   ├── {{event_title}}
   │   ├── {{event_date}}
   │   ├── {{event_location}}
   │   ├── {{event_description}}
   │   └── {{confirmation_number}}
   │
   ├── Create SendGrid Mail object
   │   ├── From: SENDER_EMAIL
   │   ├── To: User's email
   │   ├── Subject: "Registration Confirmed: [Event]"
   │   └── HTML Content: Populated template
   │
   ├── Send via SendGrid API
   │   └── Using SENDGRID_API_KEY
   │
   ├── Handle response:
   │   ├── Success (200) → Update database
   │   └── Error → Log & categorize error
   │
   └── Return result to caller
```

---

## 🔒 Security & Configuration

```
.env file (MUST CONFIGURE!)
├── SENDGRID_API_KEY      → Get from SendGrid dashboard
├── SENDER_EMAIL          → Must be verified in SendGrid
├── SENDER_NAME           → Display name for emails
├── SECRET_KEY            → Flask session security
└── DATABASE_URL          → SQLite database path
```

---

## 🧪 Testing Workflow

```
1. Start Server
   └── python app.py
       └── Creates database tables
       └── Starts Flask on port 5000

2. Run Tests
   └── python test_api.py
       ├── Health check
       ├── Create events
       ├── Register users
       ├── Test validations
       └── Check email delivery

3. Manual Testing
   └── Use Postman/Browser
       └── Test individual endpoints
```

---

## 🎨 Email Template Features

```
confirmation_email.html
│
├── 🎨 Modern Design
│   ├── Gradient header (purple/blue)
│   ├── Responsive layout
│   └── Professional typography
│
├── 📋 Content Sections
│   ├── Personalized greeting
│   ├── Event details card
│   ├── Confirmation number
│   ├── Important notes
│   └── Footer with branding
│
└── 🔄 Dynamic Data
    ├── Attendee name
    ├── Event information
    ├── Formatted date/time
    └── Unique confirmation ID
```

---

## 🚀 Deployment Checklist

```
Local Development
├── ✅ Python installed
├── ✅ Virtual environment created
├── ✅ Dependencies installed
├── ✅ .env configured
├── ✅ SendGrid verified
└── ✅ Server running

Production Deployment
├── 🔐 Change SECRET_KEY
├── 🔐 Use production database
├── 🌐 Configure domain
├── 📧 Verify sender domain
├── 🔒 Enable HTTPS
└── 📊 Add monitoring
```

---

## 📦 Key Files to Configure

| File | Purpose | Action Required |
|------|---------|----------------|
| `.env` | Environment variables | ✅ MUST EDIT |
| `templates/confirmation_email.html` | Email design | Optional customization |
| `config.py` | App configuration | Review settings |
| `app.py` | Main application | No changes needed |

---

## 🎯 Success Indicators

```
✅ Server starts without errors
✅ Database file created (instance/event_registration.db)
✅ API endpoints respond correctly
✅ Events can be created
✅ Registrations are saved
✅ Emails are sent successfully
✅ Test script passes all tests
```

---

**This structure ensures:**
- 🔧 Easy configuration
- 📧 Robust email handling
- 🗄️ Simple database management
- 🧪 Comprehensive testing
- 📚 Clear documentation
