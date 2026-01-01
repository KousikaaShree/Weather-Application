# 🔧 Fix "Invalid API key" Error - Quick Guide

## The Problem
You're seeing: **"Invalid API key. Please check your configuration."**

This means your OpenWeatherMap API key is missing or incorrect.

## ✅ Solution (3 Steps)

### Step 1: Get Your API Key

1. **Visit OpenWeatherMap:**
   - Go to: https://openweathermap.org/api
   
2. **Sign Up (Free):**
   - Click "Sign Up" button
   - Create an account (it's free!)
   - Verify your email

3. **Get Your API Key:**
   - After logging in, visit: https://home.openweathermap.org/api_keys
   - You'll see your API key (a long string like: `abc123def456...`)
   - Click "Copy" to copy it
   - **Note:** New keys may take 10-60 minutes to activate

### Step 2: Create .env File

Create a file named `.env` in your project folder (`D:\projects\Weather App\`) with this content:

```env
WEATHER_API_KEY=paste_your_api_key_here
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
SECRET_KEY=any-random-secret-key
```

**Important:**
- Replace `paste_your_api_key_here` with your actual API key
- No quotes needed
- No spaces around the `=` sign
- Each line should be separate

### Step 3: Restart the Server

1. **Stop the current server:**
   - Press `Ctrl+C` in the terminal

2. **Start it again:**
   ```bash
   python app.py
   ```

3. **Test it:**
   - Go to http://localhost:5000
   - Try searching for a city
   - It should work now! ✅

## Verify It Worked

Run this command to check:
```bash
python check_env.py
```

You should see:
```
✓ WEATHER_API_KEY: Set
```

## Alternative: Use the Setup Script

Instead of manually creating the .env file, you can use:

```bash
python setup_api_key.py
```

This will guide you through entering your API key interactively.

## Still Not Working?

1. **Check the .env file location:**
   - Make sure it's in: `D:\projects\Weather App\.env`
   - Not in a subfolder

2. **Check the format:**
   - No extra spaces
   - No quotes around values
   - Each variable on its own line

3. **Wait for activation:**
   - New API keys take 10-60 minutes to activate
   - Check your OpenWeatherMap dashboard for "Active" status

4. **Test your API key:**
   ```bash
   python -c "import requests; import config; r = requests.get('https://api.openweathermap.org/data/2.5/weather?q=London&appid=' + config.WEATHER_API_KEY); print('✓ Works!' if r.status_code == 200 else '✗ Invalid key')"
   ```

## Example .env File

Here's a complete example (replace with your actual values):

```env
WEATHER_API_KEY=1234567890abcdefghijklmnopqrstuvwxyz
EMAIL_ADDRESS=myemail@gmail.com
EMAIL_PASSWORD=abcd efgh ijkl mnop
SECRET_KEY=my-secret-key-12345
```

---

**That's it!** Once you've added your API key and restarted the server, the error should be gone. 🎉

