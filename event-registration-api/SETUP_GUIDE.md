# 🚀 Quick Setup Guide for Non-Technical Users

This guide will help you set up and run the Event Registration API on your computer.

## 📦 What You'll Need

1. **Python** - Download from [python.org](https://www.python.org/downloads/)
   - Download version 3.8 or higher
   - ✅ **IMPORTANT**: Check "Add Python to PATH" during installation

2. **SendGrid Account** - Free email service
   - Sign up at [sendgrid.com](https://sendgrid.com)
   - Free tier: 100 emails per day

3. **Text Editor** - To edit configuration files
   - Notepad (Windows built-in)
   - VS Code (recommended) - [code.visualstudio.com](https://code.visualstudio.com)

---

## 🎯 Step-by-Step Setup (10 minutes)

### Step 1: Install Python ⏱️ 3 minutes

1. Go to [python.org/downloads](https://www.python.org/downloads/)
2. Click "Download Python 3.x.x"
3. Run the installer
4. ✅ **CHECK THE BOX**: "Add Python to PATH"
5. Click "Install Now"
6. Wait for installation to complete

**Verify Installation:**
- Open Command Prompt (search "cmd" in Windows)
- Type: `python --version`
- You should see: `Python 3.x.x`

---

### Step 2: Setup SendGrid Account ⏱️ 5 minutes

#### 2.1 Create Account
1. Go to [sendgrid.com](https://sendgrid.com)
2. Click "Start for Free"
3. Fill in your details
4. Verify your email address

#### 2.2 Get API Key
1. Login to SendGrid Dashboard
2. Click **Settings** (left sidebar)
3. Click **API Keys**
4. Click **Create API Key** (blue button)
5. Name it: `event-registration-api`
6. Select **Full Access** (or Restricted Access with Mail Send permission)
7. Click **Create & View**
8. **COPY THE API KEY** - You won't see it again!
   - It looks like: `SG.xxxxxxxxxxxxxxxxxxxxxx`

#### 2.3 Verify Sender Email
1. In SendGrid Dashboard, click **Settings** → **Sender Authentication**
2. Click **Verify a Single Sender**
3. Fill in the form:
   - From Name: Your Event Team
   - From Email: your-email@gmail.com (or any email you own)
   - Reply To: same as above
   - Company Address: Your address
4. Click **Create**
5. **Check your email** and click the verification link
6. Wait for "Verified" status in SendGrid

---

### Step 3: Configure the Application ⏱️ 2 minutes

1. Open the project folder: `event-registration-api`

2. Find the file named `.env` (you may need to show hidden files)

3. Open `.env` with Notepad or VS Code

4. Replace these values:
   ```env
   SENDGRID_API_KEY=SG.paste-your-api-key-here
   SENDER_EMAIL=your-verified-email@gmail.com
   SENDER_NAME=Your Event Team
   ```

5. Save the file (Ctrl+S)

---

### Step 4: Run the Application ⏱️ 2 minutes

#### Option A: Using Command Prompt

1. Open Command Prompt
2. Navigate to project folder:
   ```cmd
   cd "e:\Manish Backup\Manish Jethwa\Project Training\XcellenceIt_Reassessment_Practical_Test\event-registration-api"
   ```

3. Activate virtual environment:
   ```cmd
   venv\Scripts\activate
   ```
   - You should see `(venv)` at the start of your command line

4. Run the application:
   ```cmd
   python app.py
   ```

5. You should see:
   ```
   🚀 Event Registration API Server Starting...
   📍 Server: http://localhost:5000
   ```

#### Option B: Double-Click Method (Easier!)

1. Create a file named `start_server.bat` in the project folder
2. Add this content:
   ```batch
   @echo off
   cd /d "%~dp0"
   call venv\Scripts\activate
   python app.py
   pause
   ```
3. Save and double-click `start_server.bat` to run the server

---

## 🧪 Testing the API

### Method 1: Using Your Web Browser

1. Make sure the server is running (see Step 4)
2. Open your browser
3. Visit: `http://localhost:5000`
4. You should see API information

### Method 2: Using the Test Script

1. Open a **NEW** Command Prompt (keep the server running in the first one)
2. Navigate to project folder
3. Activate virtual environment:
   ```cmd
   venv\Scripts\activate
   ```
4. Run the test script:
   ```cmd
   python test_api.py
   ```
5. Watch the tests run!
6. **Check your email** for confirmation message

---

## 📧 Testing Email Functionality

1. Make sure server is running
2. Run the test script (see above)
3. Check the email address you used in SendGrid
4. You should receive a beautiful confirmation email!

---

## 🔧 Common Issues & Solutions

### Issue: "Python is not recognized"
**Solution:** 
- Reinstall Python
- Make sure to check "Add Python to PATH"

### Issue: "No module named 'flask'"
**Solution:**
- Make sure virtual environment is activated
- Run: `pip install -r requirements.txt`

### Issue: "Email not sending"
**Solution:**
- Check SENDGRID_API_KEY in `.env` file
- Verify sender email in SendGrid dashboard
- Check server logs for error messages

### Issue: "Port 5000 already in use"
**Solution:**
- Close other applications using port 5000
- Or change port in `app.py`: `app.run(port=5001)`

### Issue: "Cannot connect to API"
**Solution:**
- Make sure the server is running
- Check for error messages in the server window
- Try restarting the server

---

## 📱 Using the API

### Create an Event
Use Postman or any API testing tool:

```http
POST http://localhost:5000/api/events/create
Content-Type: application/json

{
  "title": "My First Event",
  "description": "This is a test event",
  "date": "2026-03-15T10:00:00",
  "capacity": 50,
  "location": "Mumbai, India"
}
```

### Register for Event
```http
POST http://localhost:5000/api/events/register
Content-Type: application/json

{
  "event_id": 1,
  "name": "John Doe",
  "email": "john@example.com"
}
```

### View All Events
```http
GET http://localhost:5000/api/events
```

---

## 🛑 Stopping the Server

1. Go to the Command Prompt window running the server
2. Press `Ctrl+C`
3. Type `Y` if asked to terminate

---

## 📞 Need Help?

If you encounter any issues:

1. Check the server logs (Command Prompt window)
2. Look for error messages in red
3. Refer to the "Common Issues" section above
4. Check the main README.md for detailed documentation

---

## ✅ Success Checklist

- [ ] Python installed and working
- [ ] SendGrid account created
- [ ] API Key generated and copied
- [ ] Sender email verified
- [ ] `.env` file configured
- [ ] Server starts without errors
- [ ] Test script runs successfully
- [ ] Confirmation email received

---

**🎉 Congratulations! Your Event Registration API is ready to use!**

---

## 📊 What's Included

- ✅ Complete REST API for event management
- ✅ User registration system
- ✅ Automated email confirmations
- ✅ Beautiful HTML email templates
- ✅ SQLite database (no setup needed)
- ✅ Error handling and validation
- ✅ Test scripts for verification

---

## 🚀 Next Steps

1. **Customize Email Template**: Edit `templates/confirmation_email.html`
2. **Add More Events**: Use the API to create events
3. **Build a Frontend**: Create a web page to interact with the API
4. **Deploy Online**: Use PythonAnywhere or Heroku for public access

---

**Made with ❤️ for easy deployment**
