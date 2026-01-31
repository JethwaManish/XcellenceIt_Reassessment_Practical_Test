# 🧪 Test Cases - Event Registration API

## Test Case Document
**Project:** Event Registration API  
**Version:** 1.0.0  
**Date:** January 31, 2026  
**Tester:** [Your Name]

---

## 📋 Test Case Summary

| Category | Total Test Cases | Priority |
|----------|-----------------|----------|
| Event Management | 8 | High |
| Registration Management | 10 | High |
| Business Rules | 8 | Critical |
| Email Functionality | 4 | High |
| Error Handling | 6 | Medium |
| **TOTAL** | **36** | - |

---

## 🎪 Event Management Test Cases

### TC-E001: Create Event - Valid Data
**Priority:** High  
**Type:** Positive

**Pre-conditions:**
- API server is running
- Database is accessible

**Test Steps:**
1. Send POST request to `/api/events/create`
2. Use valid event data:
   ```json
   {
     "title": "Tech Conference 2026",
     "description": "Annual technology conference",
     "date": "2026-03-15T10:00:00",
     "capacity": 100,
     "location": "Mumbai, India"
   }
   ```

**Expected Result:**
- HTTP Status: 201 Created
- Response contains event with ID
- Event saved in database
- `registered_count` = 0
- `available_spots` = 100

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail  
**Notes:** _____________________

---

### TC-E002: Create Event - Missing Required Fields
**Priority:** High  
**Type:** Negative

**Test Steps:**
1. Send POST request to `/api/events/create`
2. Omit required field (e.g., title):
   ```json
   {
     "description": "Test event",
     "date": "2026-03-15T10:00:00",
     "capacity": 100,
     "location": "Test Location"
   }
   ```

**Expected Result:**
- HTTP Status: 400 Bad Request
- Error message: "Missing required fields: title"
- Event NOT created in database

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-E003: Create Event - Invalid Date Format
**Priority:** Medium  
**Type:** Negative

**Test Steps:**
1. Send POST request with invalid date format:
   ```json
   {
     "title": "Test Event",
     "date": "15-03-2026",
     "capacity": 100,
     "location": "Test Location"
   }
   ```

**Expected Result:**
- HTTP Status: 400 Bad Request
- Error message about invalid date format
- Event NOT created

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-E004: Get All Events
**Priority:** High  
**Type:** Positive

**Pre-conditions:**
- At least 2 events exist in database

**Test Steps:**
1. Send GET request to `/api/events`

**Expected Result:**
- HTTP Status: 200 OK
- Response contains array of events
- Each event has all required fields
- `count` field shows correct number

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-E005: Get Event by ID - Valid ID
**Priority:** High  
**Type:** Positive

**Pre-conditions:**
- Event with ID 1 exists

**Test Steps:**
1. Send GET request to `/api/events/1`

**Expected Result:**
- HTTP Status: 200 OK
- Response contains event details
- All fields are populated correctly

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-E006: Get Event by ID - Invalid ID
**Priority:** Medium  
**Type:** Negative

**Test Steps:**
1. Send GET request to `/api/events/9999`

**Expected Result:**
- HTTP Status: 404 Not Found
- Error message: "Event with ID 9999 not found"

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-E007: Delete Event - No Registrations
**Priority:** High  
**Type:** Positive

**Pre-conditions:**
- Event exists with no registrations

**Test Steps:**
1. Create event
2. Send DELETE request to `/api/events/{event_id}`

**Expected Result:**
- HTTP Status: 200 OK
- Success message
- Event deleted from database

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-E008: Delete Event - With Registrations (Business Rule 4)
**Priority:** Critical  
**Type:** Negative

**Pre-conditions:**
- Event exists with at least 1 registration

**Test Steps:**
1. Create event
2. Register a user
3. Try to delete event

**Expected Result:**
- HTTP Status: 400 Bad Request
- Error: "Cannot delete event. X registration(s) exist"
- Suggestion provided
- Event NOT deleted

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

## 👥 Registration Management Test Cases

### TC-R001: Register for Event - Valid Data
**Priority:** High  
**Type:** Positive

**Pre-conditions:**
- Event exists with available capacity
- Event date is in future

**Test Steps:**
1. Send POST request to `/api/events/register`
2. Use valid data:
   ```json
   {
     "event_id": 1,
     "name": "John Doe",
     "email": "john.doe@example.com"
   }
   ```

**Expected Result:**
- HTTP Status: 201 Created
- Registration created
- Email sent (if configured)
- `registered_count` incremented
- `available_spots` decremented

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-R002: Register - Missing Required Fields
**Priority:** High  
**Type:** Negative

**Test Steps:**
1. Send POST request without email:
   ```json
   {
     "event_id": 1,
     "name": "John Doe"
   }
   ```

**Expected Result:**
- HTTP Status: 400 Bad Request
- Error: "Missing required fields: email"
- Registration NOT created

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-R003: Register - Invalid Email Format
**Priority:** High  
**Type:** Negative

**Test Steps:**
1. Send POST request with invalid email:
   ```json
   {
     "event_id": 1,
     "name": "John Doe",
     "email": "invalid-email"
   }
   ```

**Expected Result:**
- HTTP Status: 400 Bad Request
- Error about invalid email format
- Registration NOT created

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-R004: Register - Non-existent Event
**Priority:** Medium  
**Type:** Negative

**Test Steps:**
1. Send POST request with non-existent event_id:
   ```json
   {
     "event_id": 9999,
     "name": "John Doe",
     "email": "john@example.com"
   }
   ```

**Expected Result:**
- HTTP Status: 404 Not Found
- Error: "Event with ID 9999 not found"
- Registration NOT created

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-R005: Get Registrations by Event
**Priority:** High  
**Type:** Positive

**Pre-conditions:**
- Event exists with at least 1 registration

**Test Steps:**
1. Send GET request to `/api/events/{event_id}/registrations`

**Expected Result:**
- HTTP Status: 200 OK
- Array of registrations
- Correct count
- Event details included

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-R006: Get Registrations - No Registrations
**Priority:** Medium  
**Type:** Positive

**Pre-conditions:**
- Event exists with 0 registrations

**Test Steps:**
1. Send GET request to `/api/events/{event_id}/registrations`

**Expected Result:**
- HTTP Status: 200 OK
- Empty array
- Count = 0

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-R007: Cancel Registration - Valid ID
**Priority:** High  
**Type:** Positive

**Pre-conditions:**
- Registration exists

**Test Steps:**
1. Create registration
2. Send DELETE request to `/api/events/registrations/{registration_id}`

**Expected Result:**
- HTTP Status: 200 OK
- Success message
- Registration deleted
- Event capacity updated

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-R008: Cancel Registration - Invalid ID
**Priority:** Medium  
**Type:** Negative

**Test Steps:**
1. Send DELETE request to `/api/events/registrations/9999`

**Expected Result:**
- HTTP Status: 404 Not Found
- Error: "Registration with ID 9999 not found"

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-R009: Email Normalization
**Priority:** Medium  
**Type:** Positive

**Test Steps:**
1. Register with email: "John.Doe@Example.COM"
2. Try to register again with: "john.doe@example.com"

**Expected Result:**
- First registration succeeds
- Second registration fails (duplicate)
- Emails are treated as same (normalized)

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-R010: Multiple Registrations Different Events
**Priority:** Medium  
**Type:** Positive

**Pre-conditions:**
- 2 different events exist

**Test Steps:**
1. Register john@example.com for Event 1
2. Register john@example.com for Event 2

**Expected Result:**
- Both registrations succeed
- Same email can register for different events

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

## 🔒 Business Rules Test Cases

### TC-BR001: Capacity Limit (Rule 1)
**Priority:** Critical  
**Type:** Negative

**Pre-conditions:**
- Event with capacity = 2

**Test Steps:**
1. Create event with capacity 2
2. Register User 1 (succeeds)
3. Register User 2 (succeeds)
4. Register User 3 (should fail)

**Expected Result:**
- First 2 registrations succeed
- 3rd registration fails with HTTP 400
- Error: "Event is full. No more registrations accepted."
- Event shows: registered_count=2, available_spots=0

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-BR002: Duplicate Email (Rule 2)
**Priority:** Critical  
**Type:** Negative

**Test Steps:**
1. Register john@example.com for Event 1
2. Try to register john@example.com again for Event 1

**Expected Result:**
- First registration succeeds
- Second fails with HTTP 400
- Error: "You are already registered for this event"
- Shows existing registration details

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-BR003: Past Event Registration (Rule 3)
**Priority:** Critical  
**Type:** Negative

**Test Steps:**
1. Create event with date: "2025-01-15T10:00:00" (past)
2. Try to register for this event

**Expected Result:**
- Registration fails with HTTP 400
- Error: "Cannot register for past events. This event has already occurred."
- Event details included in response

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-BR004: Delete Event with Registrations (Rule 4)
**Priority:** Critical  
**Type:** Negative

**Test Steps:**
1. Create event
2. Register 2 users
3. Try to delete event
4. Cancel all registrations
5. Try to delete event again

**Expected Result:**
- Step 3: Deletion fails with HTTP 400
- Error: "Cannot delete event. 2 registration(s) exist"
- Suggestion provided
- Step 5: Deletion succeeds

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-BR005: Capacity at Boundary
**Priority:** High  
**Type:** Positive

**Test Steps:**
1. Create event with capacity 5
2. Register exactly 5 users
3. Verify event is full
4. Cancel 1 registration
5. Register new user

**Expected Result:**
- All 5 registrations succeed
- Event shows full status
- After cancellation, new registration succeeds

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-BR006: Future Event Registration
**Priority:** High  
**Type:** Positive

**Test Steps:**
1. Create event with future date
2. Register user

**Expected Result:**
- Registration succeeds
- No past event error

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-BR007: Email Case Sensitivity
**Priority:** Medium  
**Type:** Positive

**Test Steps:**
1. Register "John@Example.COM"
2. Try "john@example.com"
3. Try "JOHN@EXAMPLE.COM"

**Expected Result:**
- First succeeds
- Second and third fail (duplicate)
- All treated as same email

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-BR008: Delete Empty Event
**Priority:** Medium  
**Type:** Positive

**Test Steps:**
1. Create event
2. Don't register anyone
3. Delete event

**Expected Result:**
- Deletion succeeds
- No business rule violation

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

## 📧 Email Functionality Test Cases

### TC-EM001: Email Sent on Registration
**Priority:** High  
**Type:** Positive

**Pre-conditions:**
- SendGrid configured correctly
- Valid sender email verified

**Test Steps:**
1. Register with your real email
2. Check email inbox

**Expected Result:**
- Registration succeeds
- `email_sent` = true in response
- Email received within 1 minute
- Email contains all event details
- Confirmation number present

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-EM002: Email Content Validation
**Priority:** High  
**Type:** Positive

**Test Steps:**
1. Register for event
2. Check received email

**Expected Result:**
- Personalized greeting with attendee name
- Event title correct
- Event date formatted properly
- Event location shown
- Event description included
- Unique confirmation number
- Professional design

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-EM003: Email Failure Graceful Handling
**Priority:** Medium  
**Type:** Negative

**Pre-conditions:**
- SendGrid NOT configured (invalid API key)

**Test Steps:**
1. Register for event

**Expected Result:**
- Registration STILL succeeds (HTTP 201)
- `email_sent` = false
- Error message in `email_message`
- Registration saved in database
- `confirmation_sent` = false

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-EM004: Multiple Registrations Email
**Priority:** Medium  
**Type:** Positive

**Test Steps:**
1. Register 3 different users
2. Check all 3 email inboxes

**Expected Result:**
- All 3 receive emails
- Each email personalized correctly
- Different confirmation numbers

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

## ❌ Error Handling Test Cases

### TC-EH001: Invalid JSON Format
**Priority:** Medium  
**Type:** Negative

**Test Steps:**
1. Send POST with malformed JSON:
   ```
   {title: "Test", date: "2026-03-15"}
   ```

**Expected Result:**
- HTTP Status: 400 Bad Request
- Error about invalid JSON

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-EH002: Database Connection Error
**Priority:** Low  
**Type:** Negative

**Test Steps:**
1. Stop database
2. Try to create event

**Expected Result:**
- HTTP Status: 500 Internal Server Error
- Graceful error message

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-EH003: Invalid HTTP Method
**Priority:** Low  
**Type:** Negative

**Test Steps:**
1. Send PUT request to `/api/events/1` (not supported)

**Expected Result:**
- HTTP Status: 405 Method Not Allowed

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-EH004: Invalid Endpoint
**Priority:** Low  
**Type:** Negative

**Test Steps:**
1. Send GET to `/api/invalid-endpoint`

**Expected Result:**
- HTTP Status: 404 Not Found

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-EH005: Negative Capacity
**Priority:** Medium  
**Type:** Negative

**Test Steps:**
1. Create event with capacity: -10

**Expected Result:**
- HTTP Status: 400 Bad Request
- Error about invalid capacity

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-EH006: Zero Capacity
**Priority:** Medium  
**Type:** Negative

**Test Steps:**
1. Create event with capacity: 0

**Expected Result:**
- HTTP Status: 400 Bad Request
- Error: "Capacity must be positive"

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

## 🔧 Utility Endpoints Test Cases

### TC-UT001: Health Check
**Priority:** Low  
**Type:** Positive

**Test Steps:**
1. Send GET to `/health`

**Expected Result:**
- HTTP Status: 200 OK
- Status: "healthy"
- Database: "connected"
- Email service status shown

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

### TC-UT002: API Information
**Priority:** Low  
**Type:** Positive

**Test Steps:**
1. Send GET to `/`

**Expected Result:**
- HTTP Status: 200 OK
- API name and version
- List of all endpoints

**Actual Result:** _____________________  
**Status:** ☐ Pass ☐ Fail

---

## 📊 Test Execution Summary

**Date:** _____________________  
**Tester:** _____________________  
**Environment:** _____________________

| Category | Total | Passed | Failed | Blocked | Pass % |
|----------|-------|--------|--------|---------|--------|
| Event Management | 8 | | | | |
| Registration | 10 | | | | |
| Business Rules | 8 | | | | |
| Email | 4 | | | | |
| Error Handling | 6 | | | | |
| **TOTAL** | **36** | | | | |

---

## 🐛 Defects Found

| ID | Test Case | Severity | Description | Status |
|----|-----------|----------|-------------|--------|
| | | | | |

---

## 📝 Notes & Observations

_____________________________________________________________________________________

_____________________________________________________________________________________

_____________________________________________________________________________________

---

## ✅ Sign-off

**Tested By:** _____________________  
**Date:** _____________________  
**Signature:** _____________________

**Approved By:** _____________________  
**Date:** _____________________  
**Signature:** _____________________
