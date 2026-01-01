# How to Fix "Invalid API key" Error

## Quick Fix

The error occurs because your OpenWeatherMap API key is not configured. Here's how to fix it:

### Option 1: Use the Setup Script (Easiest)

Run this command:
```bash
python setup_api_key.py
```

The script will guide you through entering your API key.

### Option 2: Manual Setup

1. **Get your API key from OpenWeatherMap:**
   - Visit: https://openweathermap.org/api
   - Sign up for a free account (or sign in if you have one)
   - Go to the "API keys" section in your account dashboard
   - Copy your API key (it's a long string like: `abc123def456ghi789...`)

2. **Create or edit your `.env` file:**
   
   Create a file named `.env` in the project root directory with this content:
   ```
   WEATHER_API_KEY=your_actual_api_key_here
   EMAIL_ADDRESS=your_email@gmail.com
   EMAIL_PASSWORD=your_gmail_app_password
   SECRET_KEY=any-random-secret-string
   ```
   
   **Important:** Replace `your_actual_api_key_here` with your real API key from OpenWeatherMap.

3. **Restart the application:**
   - Stop the server (Ctrl+C)
   - Run `python app.py` again

## Getting Your OpenWeatherMap API Key (Step-by-Step)

1. **Go to OpenWeatherMap:**
   - Visit: https://openweathermap.org/api

2. **Create an Account:**
   - Click "Sign Up" (top right)
   - Fill in your details
   - Verify your email

3. **Get Your API Key:**
   - After logging in, go to: https://home.openweathermap.org/api_keys
   - You'll see a default API key (or create a new one)
   - Click "Copy" to copy the key

4. **Activate Your Key:**
   - New API keys may take 10-60 minutes to activate
   - You'll see "Active" status when it's ready

## Verify Your Setup

After configuring your API key, run:
```bash
python check_env.py
```

You should see:
```
✓ WEATHER_API_KEY: Set
```

## Testing Your API Key

You can test if your API key works by making a test request:
```bash
python -c "import requests; import config; r = requests.get('https://api.openweathermap.org/data/2.5/weather?q=London&appid=' + config.WEATHER_API_KEY); print('✓ API Key works!' if r.status_code == 200 else '✗ API Key invalid')"
```

## Common Issues

### "API key not found"
- Make sure the `.env` file is in the project root directory
- Check that there are no extra spaces in the `.env` file
- Ensure the line starts with `WEATHER_API_KEY=` (no spaces)

### "Invalid API key"
- Your API key might not be activated yet (wait 10-60 minutes)
- Double-check you copied the entire key correctly
- Make sure there are no extra characters or spaces

### "API key limit exceeded"
- Free tier allows 60 calls/minute
- Wait a minute and try again
- Consider upgrading to a paid plan for higher limits

## Example .env File

Here's what a complete `.env` file should look like:

```env
WEATHER_API_KEY=1234567890abcdefghijklmnopqrstuvwxyz
EMAIL_ADDRESS=yourname@gmail.com
EMAIL_PASSWORD=abcd efgh ijkl mnop
SECRET_KEY=my-super-secret-key-12345
```

**Note:** 
- Don't use quotes around the values
- No spaces around the `=` sign
- Each variable on its own line

## After Setup

Once your API key is configured:
1. Restart the Flask server
2. Try searching for a city
3. The weather data should load successfully!

---

**Need help?** Check the main README.md for more information.

