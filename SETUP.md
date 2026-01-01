# Quick Setup Guide

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Configure Environment Variables

Create a `.env` file in the project root with the following content:

```
WEATHER_API_KEY=your_openweathermap_api_key
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
SECRET_KEY=any-random-string-for-security
```

### Getting API Keys:

1. **OpenWeatherMap API Key**:
   - Visit: https://openweathermap.org/api
   - Sign up (free)
   - Get your API key from the dashboard

2. **Gmail App Password**:
   - Go to Google Account → Security
   - Enable 2-Step Verification
   - Go to App Passwords
   - Generate password for "Mail"
   - Use this 16-character password (not your regular Gmail password)

## Step 3: Run the Application

```bash
python app.py
```

## Step 4: Open in Browser

Navigate to: `http://localhost:5000`

## Troubleshooting

- **Module not found**: Make sure you activated your virtual environment
- **API errors**: Check your API key is correct
- **Email errors**: Verify Gmail app password is correct
- **Port in use**: Change port in `app.py` (line 244)

