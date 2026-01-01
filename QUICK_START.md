# Quick Start Guide - Weatherly

## ✅ The Application is Now Running!

The server is running on **http://localhost:5000**

Open your browser and navigate to that address to use the application.

## How to Run the Application

### Method 1: Using Python directly (Recommended)
```bash
python app.py
```

### Method 2: Using the startup script
```bash
python run.py
```

### Method 3: Using the batch file (Windows)
Double-click `start.bat` or run:
```bash
start.bat
```

## First Time Setup

1. **Configure your .env file** with your API keys:
   ```
   WEATHER_API_KEY=your_openweathermap_api_key
   EMAIL_ADDRESS=your_email@gmail.com
   EMAIL_PASSWORD=your_gmail_app_password
   SECRET_KEY=any-random-string
   ```

2. **The database will be created automatically** on first run (no setup needed!)

## Using the Application

1. **Open** http://localhost:5000 in your browser
2. **Sign Up** or **Login** to enable automatic rain alerts
3. **Click the location button (📍)** to get weather for your current location
4. **Or search** for any city name
5. **Receive automatic email alerts** when rain is predicted for your location

## Troubleshooting

### ⚠️ "Invalid API key" Error

**This is the most common issue!** Your OpenWeatherMap API key needs to be configured.

**Quick Fix:**
1. Get your free API key from: https://openweathermap.org/api
   - Sign up for a free account
   - Go to: https://home.openweathermap.org/api_keys
   - Copy your API key

2. Create a `.env` file in the project root with:
   ```
   WEATHER_API_KEY=your_actual_api_key_here
   EMAIL_ADDRESS=your_email@gmail.com
   EMAIL_PASSWORD=your_gmail_app_password
   SECRET_KEY=any-random-string
   ```

3. **Restart the server** (stop with Ctrl+C, then run `python app.py` again)

**Or use the setup script:**
```bash
python setup_api_key.py
```

**For detailed instructions, see:** `API_KEY_SETUP.md`

### If you get "Module not found" errors:
```bash
python -m pip install Flask Flask-Login Flask-SQLAlchemy requests python-dotenv werkzeug
```

### If port 5000 is already in use:
Edit `app.py` and change the port:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### To stop the server:
Press `Ctrl+C` in the terminal where the server is running

## Features Available

✅ User Authentication (Login/Signup)
✅ Automatic Location Detection
✅ Weather Search by City
✅ Rain Alerts with Specific Dates
✅ Email Notifications
✅ Dark/Light Mode Toggle
✅ Responsive Design

Enjoy using Weatherly! ☔

