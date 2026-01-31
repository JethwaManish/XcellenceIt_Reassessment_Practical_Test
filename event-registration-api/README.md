# 🎉 Event Registration API

A professional Flask-based REST API for event management and registration with automated email confirmations via SendGrid.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [API Endpoints](#api-endpoints)
- [Business Rules](#business-rules)
- [Email Notifications](#email-notifications)
- [Testing](#testing)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [License](#license)

---

## ✨ Features

### Core Functionality
- ✅ **Event Management**: Create, view, and delete events
- ✅ **User Registration**: Register users for events with validation
- ✅ **Email Confirmations**: Automated professional HTML emails via SendGrid
- ✅ **Capacity Management**: Automatic tracking of available spots
- ✅ **Business Rules Enforcement**: Comprehensive validation logic

### Technical Features
- ✅ **RESTful API**: Clean, well-documented endpoints
- ✅ **SQLite Database**: Easy setup, no external dependencies
- ✅ **CORS Support**: Ready for frontend integration
- ✅ **Error Handling**: Robust error handling with meaningful messages
- ✅ **Email Service**: Graceful degradation if email fails
- ✅ **Logging**: Comprehensive logging for debugging

---

## 🛠️ Tech Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.8+ | Backend language |
| **Flask** | 3.0.0 | Web framework |
| **SQLAlchemy** | 3.1.1 | ORM for database |
| **SendGrid** | 6.11.0 | Email service |
| **SQLite** | 3 | Database |
| **email-validator** | 2.1.0 | Email validation |

---

## 📁 Project Structure

```
event-registration-api/
├── 📄 app.py                          # Main Flask application
├── 📄 config.py                       # Configuration management
├── 📄 models.py                       # Database models
├── 📄 requirements.txt                # Python dependencies
├── 📄 .env.example                    # Environment variables template
├── 📄 .gitignore                      # Git ignore rules
│
├── 📂 routes/
│   ├── __init__.py
│   └── events.py                      # Event & registration endpoints
│
├── 📂 services/
│   ├── __init__.py
│   └── email_service.py               # SendGrid email service
│
├── 📂 templates/
│   └── confirmation_email.html        # Email template
│
├── 📂 instance/
│   └── event_registration.db          # SQLite database (auto-created)
│
└── 📚 Documentation/
    ├── README.md                      # This file
    ├── API_DOCUMENTATION.md           # Complete API reference
    ├── BUSINESS_RULES.md              # Business rules guide
    ├── SENDGRID_SETUP_GUIDE.md        # Email setup guide
    ├── TEST_CASES.md                  # Test case document
    └── POSTMAN_GUIDE.md               # Postman collection guide
```

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git

### Step 1: Clone the Repository
```bash
git clone https://github.com/JethwaManish/XcellenceIt_Reassessment_Practical_Test.git
cd XcellenceIt_Reassessment_Practical_Test/event-registration-api
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
```bash
# Copy example file
cp .env.example .env

# Edit .env file with your credentials
# See Configuration section below
```

### Step 5: Run the Application
```bash
python app.py
```

The API will be available at: `http://localhost:5000`

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Flask Configuration
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here

# Database Configuration
DATABASE_URL=sqlite:///event_registration.db

# SendGrid Configuration (Optional - for email notifications)
SENDGRID_API_KEY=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
SENDER_EMAIL=manishjethwa1234567890@gmail.com
SENDER_NAME=Event Registration System

# Application Settings
MAX_REGISTRATIONS_PER_EVENT=100
ENABLE_EMAIL_NOTIFICATIONS=True
```

### SendGrid Setup (Optional)

For email confirmations, you'll need a SendGrid account:

1. Sign up at: https://signup.sendgrid.com/ (FREE - 100 emails/day)
2. Get your API key from: Settings → API Keys
3. Verify your sender email: Settings → Sender Authentication
4. Update `.env` file with your credentials

📚 **Detailed Guide:** See `SENDGRID_SETUP_GUIDE.md`

---

## 📡 API Endpoints

### Event APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/events/create` | Create a new event |
| GET | `/api/events` | Get all events |
| GET | `/api/events/{id}` | Get event by ID |
| DELETE | `/api/events/{id}` | Delete event (if no registrations) |

### Registration APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/events/register` | Register for an event |
| GET | `/api/events/{id}/registrations` | Get all registrations for an event |
| DELETE | `/api/events/registrations/{id}` | Cancel a registration |

### Utility APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| GET | `/health` | Health check |

📚 **Complete API Documentation:** See `API_DOCUMENTATION.md`

---

## 🔒 Business Rules

The API enforces the following business rules:

1. ✅ **Event capacity cannot be exceeded**
   - Users cannot register if event is full
   
2. ✅ **Same email cannot register twice for the same event**
   - Duplicate prevention with email normalization
   
3. ✅ **Registration for past events is not allowed**
   - Date validation against current time
   
4. ✅ **Event cannot be deleted if registrations exist**
   - Must cancel all registrations first

📚 **Detailed Business Rules:** See `BUSINESS_RULES.md`

---

## 📧 Email Notifications

### Features
- ✅ Professional HTML email template
- ✅ Personalized with attendee name
- ✅ Complete event details
- ✅ Unique confirmation number
- ✅ Mobile-responsive design
- ✅ Graceful degradation if email fails

### Email Content
When a user registers, they receive:
- Personalized greeting
- Event title, date, location, description
- Unique confirmation number (e.g., EVT0001-REG00001)
- Professional branding

### Setup
See `SENDGRID_SETUP_GUIDE.md` for complete setup instructions.

---

## 🧪 Testing

### Quick Test with cURL

**Create an Event:**
```bash
curl -X POST http://localhost:5000/api/events/create \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Tech Conference 2026",
    "description": "Annual technology conference",
    "date": "2026-03-15T10:00:00",
    "capacity": 100,
    "location": "Mumbai, India"
  }'
```

**Register for Event:**
```bash
curl -X POST http://localhost:5000/api/events/register \
  -H "Content-Type: application/json" \
  -d '{
    "event_id": 1,
    "name": "John Doe",
    "email": "john@example.com"
  }'
```

### Automated Tests
```bash
python test_api.py
```

### Postman Collection
Import `Event_Registration_API.postman_collection.json` into Postman for easy testing.

📚 **Test Cases:** See `TEST_CASES.md` for 36 detailed test cases

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| `README.md` | This file - project overview |
| `API_DOCUMENTATION.md` | Complete API reference with examples |
| `BUSINESS_RULES.md` | Business rules implementation guide |
| `BUSINESS_RULES_COMPLIANCE.md` | Compliance confirmation |
| `SENDGRID_SETUP_GUIDE.md` | Step-by-step email setup |
| `EMAIL_SETUP_QUICKSTART.md` | Quick email configuration guide |
| `TEST_CASES.md` | 36 detailed test cases |
| `POSTMAN_GUIDE.md` | Postman collection usage guide |
| `PROJECT_STRUCTURE.md` | Visual project architecture |
| `SETUP_GUIDE.md` | Non-technical user setup guide |

---

## 🎯 Quick Start Guide

1. **Clone the repository**
   ```bash
   git clone https://github.com/JethwaManish/XcellenceIt_Reassessment_Practical_Test.git
   cd XcellenceIt_Reassessment_Practical_Test/event-registration-api
   ```

2. **Setup environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```

3. **Configure (optional)**
   ```bash
   cp .env.example .env
   # Edit .env with your SendGrid credentials
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Test the API**
   - Open browser: http://localhost:5000
   - Or use Postman collection
   - Or run: `python test_api.py`

---

## 🔐 Security

- ✅ Environment variables for sensitive data
- ✅ `.env` file excluded from Git
- ✅ Input validation on all endpoints
- ✅ Email format validation
- ✅ SQL injection prevention (SQLAlchemy ORM)
- ✅ Error message sanitization

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👨‍💻 Author

**Manish Jethwa**
- GitHub: [@JethwaManish](https://github.com/JethwaManish)
- Repository: [XcellenceIt_Reassessment_Practical_Test](https://github.com/JethwaManish/XcellenceIt_Reassessment_Practical_Test)

---

## 🙏 Acknowledgments

- Flask framework for the excellent web framework
- SendGrid for email delivery service
- SQLAlchemy for the powerful ORM
- All contributors and testers

---

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check the documentation in the `docs/` folder
- Review the test cases in `TEST_CASES.md`

---

## 🎉 Features Roadmap

Future enhancements planned:
- [ ] User authentication and authorization
- [ ] Event cancellation emails
- [ ] Reminder emails before events
- [ ] QR code generation for tickets
- [ ] Admin dashboard
- [ ] Payment integration
- [ ] Multiple event categories
- [ ] Event search and filtering
- [ ] Waitlist functionality
- [ ] Export registrations to CSV

---

## 📊 Project Status

**Version:** 1.0.0  
**Status:** ✅ Production Ready  
**Last Updated:** January 31, 2026

**Features:**
- ✅ All core features implemented
- ✅ All business rules enforced
- ✅ Email notifications working
- ✅ Comprehensive documentation
- ✅ 36 test cases documented
- ✅ Postman collection included

---

**⭐ If you find this project helpful, please give it a star on GitHub!**
