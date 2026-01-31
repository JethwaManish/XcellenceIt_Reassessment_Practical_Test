# 📧 Email Configuration - Quick Start

## 🎯 What You Need to Do

To enable email confirmations, you need **3 things from SendGrid**:

---

## 📝 Required Credentials

### 1. **SendGrid API Key**
```
Format: SG.xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
Where to get: SendGrid Dashboard → Settings → API Keys
```

### 2. **Verified Sender Email**
```
Format: your-email@gmail.com (or any email you own)
Where to verify: SendGrid Dashboard → Settings → Sender Authentication
```

### 3. **Sender Name**
```
Format: Any name you want (e.g., "Event Registration System")
```

---

## 🔧 Configuration File

**File to edit:** `.env` (in project root)

**Current values (NEED TO UPDATE):**
```env
SENDGRID_API_KEY=your-sendgrid-api-key-here
SENDER_EMAIL=your-verified-sender@example.com
SENDER_NAME=Event Registration System
```

**Example with REAL values:**
```env
SENDGRID_API_KEY=SG.abc123xyz789_your_actual_long_api_key_here
SENDER_EMAIL=manish.jethwa@gmail.com
SENDER_NAME=Event Registration System
```

---

## ⚡ Quick Setup (10 Minutes)

### Step 1: Create SendGrid Account (FREE)
1. Go to: https://signup.sendgrid.com/
2. Sign up (no credit card needed)
3. Verify your email

### Step 2: Get API Key
1. Login to SendGrid
2. Go to: Settings → API Keys
3. Click "Create API Key"
4. Name it: "Event Registration API"
5. Select "Full Access"
6. **COPY THE KEY** (you won't see it again!)

### Step 3: Verify Sender Email
1. Go to: Settings → Sender Authentication
2. Click "Verify a Single Sender"
3. Fill in your email details
4. Check your email and click verification link

### Step 4: Update `.env` File
1. Open `.env` file in your project
2. Replace these 3 values:
   - `SENDGRID_API_KEY` = Your copied API key
   - `SENDER_EMAIL` = Your verified email
   - `SENDER_NAME` = Any name you want
3. Save the file

### Step 5: Restart Server
```bash
# Stop server (Ctrl+C)
# Start again
python app.py
```

### Step 6: Test It!
```bash
curl -X POST http://localhost:5000/api/events/register \
  -H "Content-Type: application/json" \
  -d '{
    "event_id": 1,
    "name": "Your Name",
    "email": "your-email@gmail.com"
  }'
```

**Check your email inbox!** 📧

---

## ✅ Success Indicators

You'll know it's working when:

1. **Server starts with:**
   ```
   ✅ SendGrid email service initialized
   📧 Sender: Event Registration System <your-email@gmail.com>
   ```

2. **Registration response shows:**
   ```json
   {
     "email_sent": true,
     "email_message": "Confirmation email sent successfully"
   }
   ```

3. **Email arrives in your inbox** (check spam if not in inbox)

---

## 📧 What the Email Contains

When someone registers, they receive:

✅ **Personalized greeting** with their name  
✅ **Event details**: Title, Date, Location, Description  
✅ **Unique confirmation number**: EVT0001-REG00001  
✅ **Professional design** with gradients and branding  

**Example:**
```
Subject: Event Registration Confirmation

Dear John Doe,

Thank you for registering for Tech Conference 2026!

Event Details:
- Date: March 15, 2026 at 10:00 AM
- Location: Mumbai, India
- Description: Annual technology conference

Your Confirmation Number: EVT0001-REG00001

See you at the event!
```

---

## 🔍 How It Works

```
User registers
    ↓
API validates data
    ↓
Saves to database
    ↓
Loads email template (templates/confirmation_email.html)
    ↓
Replaces {{placeholders}} with actual data
    ↓
Sends email via SendGrid API
    ↓
Updates database: confirmation_sent = true
    ↓
Returns success response
```

---

## 📁 Related Files

### 1. **Email Service**
- **File:** `services/email_service.py`
- **Purpose:** Handles all email sending logic
- **Key function:** `send_confirmation_email()`

### 2. **Email Template**
- **File:** `templates/confirmation_email.html`
- **Purpose:** HTML design for confirmation emails
- **Customizable:** Yes! Edit to change design

### 3. **Configuration**
- **File:** `.env`
- **Purpose:** Stores SendGrid credentials
- **Security:** Never commit to Git!

---

## 🛠️ Troubleshooting

### Problem: "SendGrid API key not configured"
**Solution:**
1. Check `.env` file has `SENDGRID_API_KEY`
2. Make sure it starts with `SG.`
3. Restart server

### Problem: Email not received
**Solutions:**
1. **Check spam folder** (most common!)
2. Wait 2-3 minutes
3. Verify sender email in SendGrid
4. Check SendGrid Activity page

### Problem: "Sender email not verified"
**Solution:**
1. Go to SendGrid → Sender Authentication
2. Verify your email
3. Use EXACT same email in `.env`

---

## 💰 SendGrid Pricing

**Free Tier (Perfect for you!):**
- ✅ 100 emails per day
- ✅ Forever free
- ✅ No credit card required
- ✅ Full API access

**Paid Plans (if you need more):**
- Essentials: $19.95/month (50,000 emails)
- Pro: $89.95/month (100,000 emails)

---

## 📚 Documentation Links

- **SendGrid Setup Guide:** `SENDGRID_SETUP_GUIDE.md` (detailed)
- **API Documentation:** `API_DOCUMENTATION.md`
- **Test Cases:** `TEST_CASES.md`
- **SendGrid Docs:** https://docs.sendgrid.com/

---

## 🎯 Current Status

### ❌ Email NOT Configured (Default)
Your `.env` file currently has:
```env
SENDGRID_API_KEY=your-sendgrid-api-key-here
SENDER_EMAIL=your-verified-sender@example.com
```

**What happens:**
- Registrations still work ✅
- Emails are NOT sent ❌
- Response shows: `"email_sent": false`
- No errors (graceful degradation)

### ✅ Email Configured (After Setup)
After you update `.env`:
```env
SENDGRID_API_KEY=SG.your_real_key_here
SENDER_EMAIL=your-real-email@gmail.com
```

**What happens:**
- Registrations work ✅
- Emails ARE sent ✅
- Response shows: `"email_sent": true`
- Users receive beautiful confirmation emails 📧

---

## 🚀 Next Steps

1. **Read:** `SENDGRID_SETUP_GUIDE.md` for detailed instructions
2. **Create:** SendGrid account (10 minutes)
3. **Update:** `.env` file with your credentials
4. **Restart:** Server
5. **Test:** Register with your email
6. **Verify:** Check your inbox

---

## 📞 Need Help?

### Detailed Guide:
- See: `SENDGRID_SETUP_GUIDE.md`

### SendGrid Support:
- Docs: https://docs.sendgrid.com/
- Support: https://support.sendgrid.com/

### Test Cases:
- See: `TEST_CASES.md` (TC-EM001 to TC-EM004)

---

## ✨ Summary

**To enable emails, you need to:**
1. ✅ Create SendGrid account (FREE)
2. ✅ Get API key
3. ✅ Verify sender email
4. ✅ Update `.env` file
5. ✅ Restart server

**Time required:** 10 minutes  
**Cost:** FREE (100 emails/day)  
**Difficulty:** Easy (step-by-step guide provided)

---

**Ready to get started?** Open `SENDGRID_SETUP_GUIDE.md` for detailed instructions! 🚀
