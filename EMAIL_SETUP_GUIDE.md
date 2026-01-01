# 📧 Email Notifications Setup Guide

## Why You're Not Receiving Emails

Email notifications are sent automatically when **ALL** of these conditions are met:

1. ✅ **You are logged in** to your account
2. ✅ **You have saved your location** (by clicking the location button or searching for a city)
3. ✅ **Rain is predicted** for your location
4. ✅ **Email configuration is correct** in `.env` file

## Testing Email Functionality

### Option 1: Test Email Sending (Recommended)

Run this script to test if your email configuration works:

```bash
python test_email.py
```

This will send a test email to verify your Gmail SMTP settings are correct.

### Option 2: Test Rain Alert Email

Run this script to send a test rain alert:

```bash
python test_rain_alert.py
```

This simulates a rain alert email so you can see the format.

## Setting Up Gmail for Email Notifications

### Step 1: Enable 2-Step Verification

1. Go to: https://myaccount.google.com/security
2. Find "2-Step Verification" and enable it
3. Follow the setup process

### Step 2: Generate App Password

1. Go to: https://myaccount.google.com/apppasswords
2. Select "Mail" as the app
3. Select "Other (Custom name)" as device
4. Enter "Weatherly" as the name
5. Click "Generate"
6. Copy the 16-character password (it looks like: `abcd efgh ijkl mnop`)

### Step 3: Update .env File

Update your `.env` file with:

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=abcd efgh ijkl mnop
```

**Important:** 
- Use the **App Password**, not your regular Gmail password
- Remove spaces or keep them (both work)
- No quotes needed

### Step 4: Restart Server

After updating `.env`, restart your Flask server:
1. Press `Ctrl+C` to stop
2. Run `python app.py` again

## How to Receive Real Rain Alerts

1. **Sign up/Login:**
   - Click "login or sign up" on the website
   - Create an account or log in

2. **Set Your Location:**
   - Click the location button (📍) to use your current location
   - OR search for your city
   - Your location will be saved automatically

3. **Wait for Rain:**
   - The system checks for rain every 30 minutes
   - When rain is predicted, you'll receive an email automatically
   - The email includes specific dates and times

## Troubleshooting

### "Email authentication failed"

**Problem:** Gmail App Password is incorrect or not set up.

**Solution:**
1. Verify 2-Step Verification is enabled
2. Generate a new App Password
3. Update `.env` file
4. Restart server

### "No email received"

**Check:**
1. Are you logged in? (Check if your username shows in the header)
2. Is your location saved? (Search for a city or use location button)
3. Is rain actually predicted? (Check the weather card - it shows rain alert if predicted)
4. Check spam/junk folder
5. Run `python test_email.py` to test email sending

### "Email sent successfully" but no email received

**Possible causes:**
1. Email went to spam folder
2. Gmail is blocking the email
3. Email address is incorrect
4. Check Gmail's "All Mail" folder

## Testing Checklist

- [ ] Run `python test_email.py` - Does it send successfully?
- [ ] Are you logged in on the website?
- [ ] Have you set your location?
- [ ] Is rain predicted for your location? (Check weather card)
- [ ] Check spam/junk folder
- [ ] Verify `.env` file has correct EMAIL_ADDRESS and EMAIL_PASSWORD

## Manual Test

To manually trigger a rain alert for testing:

1. Log in to your account
2. Search for a city that currently has rain (or wait for rain in your area)
3. When rain is detected, the email should be sent automatically
4. Check your inbox

---

**Need help?** Run the test scripts first to verify your email configuration is working!

