# 📮 Postman Collection - Import Guide

## 🎯 Quick Start

### Step 1: Import Collection into Postman

1. **Open Postman** (Download from [postman.com](https://www.postman.com/downloads/) if not installed)

2. **Import the Collection:**
   - Click **Import** button (top left)
   - Click **Upload Files**
   - Select `Event_Registration_API.postman_collection.json`
   - Click **Import**

3. **Collection Imported!** You should see "Event Registration API" in your collections

---

## 📂 Collection Structure

The collection is organized into 4 folders:

### 1. **Event APIs** (4 endpoints)
- ✅ Create Event
- ✅ Get All Events
- ✅ Get Event by ID
- ✅ Delete Event

### 2. **Registration APIs** (3 endpoints)
- ✅ Register for Event
- ✅ Get Registrations by Event
- ✅ Cancel Registration

### 3. **Utility APIs** (2 endpoints)
- ✅ API Information
- ✅ Health Check

### 4. **Test Scenarios** (5 test cases)
- ✅ Create Multiple Events
- ✅ Test Duplicate Registration (Should Fail)
- ✅ Test Invalid Email (Should Fail)
- ✅ Test Missing Fields (Should Fail)
- ✅ Test Non-Existent Event (Should Fail)

---

## 🚀 How to Use

### Before You Start
1. **Start the Flask Server:**
   ```bash
   python app.py
   ```
   Or double-click `start_server.bat`

2. **Verify Server is Running:**
   - Open browser: http://localhost:5000
   - Should see API information

---

### Testing Workflow

#### Step 1: Create an Event
1. Open **Event APIs** → **Create Event**
2. Click **Send**
3. Note the `event_id` from response (e.g., 1)

#### Step 2: View All Events
1. Open **Event APIs** → **Get All Events**
2. Click **Send**
3. See all created events

#### Step 3: Register for Event
1. Open **Registration APIs** → **Register for Event**
2. Update `event_id` in request body if needed
3. Change email to your email address
4. Click **Send**
5. **Check your email inbox** for confirmation!

#### Step 4: View Registrations
1. Open **Registration APIs** → **Get Registrations by Event**
2. Update URL with your `event_id` (e.g., `/api/events/1/registrations`)
3. Click **Send**
4. See all registrations for that event

#### Step 5: Cancel Registration
1. Open **Registration APIs** → **Cancel Registration**
2. Update URL with `registration_id` (e.g., `/api/events/registrations/1`)
3. Click **Send**
4. Registration cancelled!

#### Step 6: Delete Event
1. Open **Event APIs** → **Delete Event**
2. Update URL with `event_id` (e.g., `/api/events/1`)
3. Click **Send**
4. Event and all registrations deleted!

---

## 🧪 Running Test Scenarios

### Test 1: Duplicate Registration Prevention
1. First, register a user (use **Register for Event**)
2. Then run **Test Scenarios** → **Test Duplicate Registration**
3. Should get error: "You are already registered for this event"

### Test 2: Email Validation
1. Run **Test Scenarios** → **Test Invalid Email**
2. Should get error: "Invalid email address"

### Test 3: Required Fields
1. Run **Test Scenarios** → **Test Missing Fields**
2. Should get error: "Missing required fields: email"

### Test 4: Non-Existent Resource
1. Run **Test Scenarios** → **Test Non-Existent Event**
2. Should get 404: "Event with ID 9999 not found"

---

## 📝 Customizing Requests

### Change Event Details
In **Create Event** request body:
```json
{
  "title": "Your Event Name",
  "description": "Your event description",
  "date": "2026-06-20T15:00:00",
  "capacity": 50,
  "location": "Your Location"
}
```

### Change Registration Details
In **Register for Event** request body:
```json
{
  "event_id": 1,
  "name": "Your Name",
  "email": "your.email@example.com"
}
```

**💡 Tip:** Use your real email to receive the confirmation email!

---

## 🔄 Collection Variables

The collection includes a variable:
- `base_url` = `http://localhost:5000`

To change the base URL:
1. Click on the collection name
2. Go to **Variables** tab
3. Update `base_url` value
4. Save

---

## 📊 Expected Responses

### ✅ Success Responses

**Create Event (201):**
```json
{
  "success": true,
  "message": "Event created successfully",
  "event": { ... }
}
```

**Register for Event (201):**
```json
{
  "success": true,
  "message": "Registration successful",
  "registration": { ... },
  "email_sent": true
}
```

**Get All Events (200):**
```json
{
  "success": true,
  "count": 2,
  "events": [ ... ]
}
```

### ❌ Error Responses

**400 - Bad Request:**
```json
{
  "success": false,
  "message": "Missing required fields: email"
}
```

**404 - Not Found:**
```json
{
  "success": false,
  "message": "Event with ID 999 not found"
}
```

---

## 🎨 Postman Tips

### Save Responses
1. After sending a request, click **Save Response**
2. Add example name
3. Useful for documentation

### Use Environment Variables
1. Create new environment
2. Add variables like `event_id`, `registration_id`
3. Use `{{event_id}}` in requests

### Organize with Folders
- Already organized for you!
- Event APIs, Registration APIs, Utility APIs, Test Scenarios

### Add Tests
Click **Tests** tab in any request:
```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Response has success field", function () {
    var jsonData = pm.response.json();
    pm.expect(jsonData).to.have.property('success');
});
```

---

## 🔍 Troubleshooting

### Issue: "Could not get any response"
**Solution:**
- Make sure Flask server is running
- Check URL is `http://localhost:5000`
- Verify port 5000 is not blocked

### Issue: "404 Not Found"
**Solution:**
- Check endpoint URL is correct
- Verify event_id or registration_id exists
- Run "Get All Events" to see available IDs

### Issue: "Email not sending"
**Solution:**
- Check `.env` file has SendGrid API key
- Verify sender email is verified in SendGrid
- Check server logs for email errors
- Registration will still succeed even if email fails

### Issue: "Event is full"
**Solution:**
- Event has reached capacity
- Delete some registrations or increase capacity
- Create a new event

---

## 📧 Email Testing

### To Test Email Functionality:

1. **Configure SendGrid** (if not done):
   - Get API key from SendGrid dashboard
   - Update `.env` file
   - Restart server

2. **Register with Your Email:**
   - Use **Register for Event**
   - Put your real email address
   - Click Send

3. **Check Your Inbox:**
   - Look for email from sender address
   - Should have professional HTML design
   - Contains event details and confirmation number

4. **Verify Email Status:**
   - Use **Get Registrations by Event**
   - Check `confirmation_sent: true`
   - Check `confirmation_sent_at` timestamp

---

## 🎯 Complete Testing Checklist

- [ ] Import collection into Postman
- [ ] Start Flask server
- [ ] Test Health Check endpoint
- [ ] Create at least 2 events
- [ ] View all events
- [ ] Get specific event by ID
- [ ] Register for event with your email
- [ ] Check email inbox for confirmation
- [ ] View registrations for event
- [ ] Test duplicate registration (should fail)
- [ ] Test invalid email (should fail)
- [ ] Cancel a registration
- [ ] Delete an event
- [ ] Verify all responses are correct

---

## 📚 Additional Resources

- **API Documentation:** See `API_DOCUMENTATION.md`
- **Setup Guide:** See `SETUP_GUIDE.md`
- **Project Structure:** See `PROJECT_STRUCTURE.md`
- **Server Logs:** Check terminal where Flask is running

---

## 🎉 Quick Test Sequence

Run these in order for a complete test:

1. **Health Check** → Should return healthy status
2. **Create Event** → Note the event_id
3. **Get All Events** → Should see your event
4. **Register for Event** → Use your email
5. **Check Email** → Verify confirmation received
6. **Get Registrations** → Should see your registration
7. **Test Duplicate** → Should fail gracefully
8. **Cancel Registration** → Should succeed
9. **Delete Event** → Should succeed

**Total Time: ~5 minutes**

---

## 💡 Pro Tips

1. **Use Variables:** Save event_id and registration_id as variables
2. **Save Examples:** Save successful responses as examples
3. **Add Descriptions:** Document what each request does
4. **Create Tests:** Add automated tests to verify responses
5. **Share Collection:** Export and share with team members

---

## 🚀 You're Ready!

The Postman collection is ready to use. Start testing your Event Registration API!

**Happy Testing! 🎊**
