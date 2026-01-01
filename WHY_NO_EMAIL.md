# 🔍 Why You're Not Receiving Email Notifications

## Quick Answer

Emails are **only sent automatically** when these 3 conditions are ALL met:

1. ✅ **You must be LOGGED IN** (sign up/login first)
2. ✅ **You must have a SAVED LOCATION** (click location button or search for city)
3. ✅ **Rain must be PREDICTED** for that location

## Step-by-Step to Receive Emails

### Step 1: Create Account & Login
1. Go to http://localhost:5000
2. Click "login or sign up"
3. Create an account (or login if you have one)
4. You should see your username in the top-right corner

### Step 2: Set Your Location
**Option A: Use Current Location**
- Click the location button (📍) next to the search bar
- Allow location access when prompted
- Your location is saved automatically

**Option B: Search for Your City**
- Search for your city name
- Your location is saved when you're logged in

### Step 3: Wait for Rain Prediction
- The system checks for rain every 30 minutes
- When rain is predicted, you'll see a rain alert badge on the weather card
- Email is sent automatically at that time

## Test Your Email Configuration

### Quick Test (Recommended)

Run this to test if emails work at all:

```bash
python test_rain_alert.py
```

Enter your email address when prompted. This will send a test rain alert email.

### Check Current Status

1. **Are you logged in?**
   - Look at the top-right of the website
   - Do you see your username? If not, you need to login

2. **Is your location set?**
   - After logging in, click the location button (📍)
   - Or search for a city
   - The location should be saved

3. **Is rain predicted?**
   - Check the weather card
   - If you see a rain alert badge (☔), rain is predicted
   - If not, there's no rain predicted right now

## Common Issues

### Issue 1: Not Logged In
**Symptom:** No username shown in header

**Fix:** 
- Click "login or sign up"
- Create an account or login

### Issue 2: Location Not Set
**Symptom:** Location button not clicked, no city searched

**Fix:**
- Click the location button (📍) to use your current location
- OR search for your city name

### Issue 3: No Rain Predicted
**Symptom:** Weather shows sunny/cloudy, no rain alert badge

**Fix:**
- This is normal! Emails only send when rain is actually predicted
- Try searching for a city that currently has rain
- Or wait for rain in your area

### Issue 4: Email Configuration Wrong
**Symptom:** Test email script fails

**Fix:**
- Check your `.env` file has correct EMAIL_ADDRESS and EMAIL_PASSWORD
- Make sure you're using Gmail App Password (not regular password)
- See `EMAIL_SETUP_GUIDE.md` for detailed instructions

## How to Test Right Now

1. **Test email sending:**
   ```bash
   python test_rain_alert.py
   ```
   Enter your email: `kousikaashree.6607@gmail.com`
   
   This will send a test email immediately.

2. **Test the full flow:**
   - Login to the website
   - Click location button (📍) or search for a city
   - If rain is predicted, you'll see the alert and receive email
   - If no rain, try searching for a rainy city (like "London" during rainy season)

## Manual Trigger (For Testing)

If you want to test the email without waiting for rain:

1. Run: `python test_rain_alert.py`
2. Enter your email address
3. You'll receive a test rain alert email

This helps verify your email configuration is working.

## What Happens When It Works

1. You login → Username appears in header
2. You set location → Location is saved
3. Rain is predicted → Rain alert badge appears on weather card
4. Email is sent → Check your inbox (and spam folder)
5. Email received → Contains dates and times of predicted rain

---

**Next Steps:**
1. Run `python test_rain_alert.py` to test email sending
2. Make sure you're logged in on the website
3. Set your location using the location button
4. Wait for rain prediction or search for a rainy city

