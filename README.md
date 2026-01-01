# Weatherly - Smart Weather Alert Application

A full-stack weather application built with Python Flask that provides real-time weather conditions and automatically sends email notifications when rain is predicted for the day.

![Weatherly](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## Features

- 🌤️ **Real-time Weather Data**: Get current temperature, humidity, wind speed, and weather conditions
- 🌧️ **Rain Prediction Alerts**: Automatic email notifications when rain is predicted with specific dates and times
- 📧 **Email Notifications**: Receive detailed rain alerts via Gmail SMTP with date information
- 👤 **User Authentication**: Login/Signup system for personalized weather alerts
- 📍 **Automatic Location Detection**: One-click access to weather for your current location
- 🗓️ **Date-Specific Alerts**: Know exactly when rain is expected with dates and times
- 🎨 **Modern UI**: Beautiful, clean interface inspired by Enhancv design
- 🌓 **Dark/Light Mode**: Toggle between themes for comfortable viewing
- 📱 **Responsive Design**: Works seamlessly on desktop and mobile devices
- ⚡ **Error Handling**: Graceful error handling for API failures and invalid inputs

## Tech Stack

- **Backend**: Python 3.8+, Flask 3.0.0, Flask-Login, Flask-SQLAlchemy
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Database**: SQLite
- **API**: OpenWeatherMap API
- **Email**: SMTP (Gmail)

## Prerequisites

Before you begin, ensure you have the following:

1. **Python 3.8 or higher** installed on your system
2. **OpenWeatherMap API Key** - Get a free API key from [OpenWeatherMap](https://openweathermap.org/api)
3. **Gmail Account** with App Password enabled for email notifications

### Getting Your API Keys

#### OpenWeatherMap API Key
1. Visit [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Navigate to API keys section
4. Copy your API key

#### Gmail App Password
1. Go to your Google Account settings
2. Enable 2-Step Verification (if not already enabled)
3. Go to App Passwords section
4. Generate a new app password for "Mail"
5. Copy the 16-character password

## Installation

1. **Clone or download this repository**
   ```bash
   cd "Weather App"
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   
   On Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   **Note**: If you encounter issues, you may need to install packages individually:
   ```bash
   pip install Flask Flask-Login Flask-SQLAlchemy requests python-dotenv werkzeug
   ```

5. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```env
   WEATHER_API_KEY=your_openweathermap_api_key_here
   EMAIL_ADDRESS=your_email@gmail.com
   EMAIL_PASSWORD=your_gmail_app_password_here
   SECRET_KEY=your_secret_key_here
   ```

   **Note**: You can also edit `config.py` directly, but using `.env` is more secure.

## Running the Application

1. **Make sure your virtual environment is activated**

2. **Run the Flask application**
   ```bash
   python app.py
   ```

3. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

4. **Search for a city** and enjoy the weather information!

## Project Structure

```
Weather App/
│
├── app.py                 # Flask backend application
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .env                  # Environment variables (create this)
│
├── templates/
│   └── index.html        # Main HTML template
│
└── static/
    ├── css/
    │   └── style.css     # Stylesheet with modern design
    └── js/
        └── main.js       # JavaScript for interactivity
```

## Usage Guide

### User Authentication

1. **Sign Up**: Click "login or sign up" to create an account
   - Enter username, email, and password (min 6 characters)
   - Account is created and you're automatically logged in
2. **Login**: Use your username and password to access your account
3. **Logout**: Click the logout button in the header when done

### Getting Weather Information

**Method 1: Search by City**
1. Enter a city name in the search bar (e.g., "London", "New York", "Tokyo")
2. Click the "Search" button or press Enter
3. View the current weather conditions

**Method 2: Use Your Location** (Recommended)
1. Click the location button (📍) next to the search bar
2. Allow location access when prompted
3. Weather for your current location will be displayed automatically
4. Your location is saved if you're logged in

### Setting Up Rain Alerts

**For Logged-in Users:**
1. Log in to your account
2. Use the location button to detect your location (or search for your city)
3. Your location is automatically saved
4. You'll receive email notifications automatically when rain is predicted
5. Emails include specific dates and times when rain is expected

**Rain Alert Features:**
- Automatic detection for your saved location
- Date-specific alerts showing exactly when rain is expected
- Multiple dates listed if rain is predicted on different days
- Email notifications sent automatically (no manual action needed)

### Dark/Light Mode

- Click the theme toggle button (🌙/☀️) in the top-right corner
- Your preference will be saved and remembered for future visits

## API Endpoints

### `POST /api/weather`
Fetches weather data for a specified city.

**Request Body:**
```json
{
  "city": "London"
}
```

**Response:**
```json
{
  "success": true,
  "weather": {
    "city": "London",
    "country": "GB",
    "temperature": 15,
    "feels_like": 14,
    "description": "Partly Cloudy",
    "main": "Clouds",
    "humidity": 65,
    "wind_speed": 12.5,
    "icon": "02d",
    "rain_predicted": false,
    "email_sent": false
  }
}
```

### `POST /api/register-email`
Registers an email address for rain alerts.

**Request Body:**
```json
{
  "city": "London",
  "email": "user@example.com"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Email registered successfully. You will receive rain alerts for this city."
}
```

## Error Handling

The application handles various error scenarios:

- **Invalid City Name**: Shows a user-friendly error message
- **API Errors**: Handles network issues and API failures gracefully
- **Email Errors**: Validates email format and handles SMTP errors
- **Missing Configuration**: Provides clear error messages for missing API keys

## Customization

### Changing Colors

Edit `static/css/style.css` and modify the CSS variables in the `:root` selector:

```css
:root {
    --accent-primary: #a8d5e2;  /* Change primary accent color */
    --accent-secondary: #f4a5ae; /* Change secondary accent color */
    /* ... */
}
```

### Modifying Email Template

Edit the `send_rain_alert_email()` function in `app.py` to customize the email message.

## Troubleshooting

### Common Issues

1. **"City not found" error**
   - Make sure you're using the correct city name
   - Try using the format "City, Country" for better results

2. **Email not sending**
   - Verify your Gmail app password is correct
   - Ensure 2-Step Verification is enabled on your Google account
   - Check that your email and password are correctly set in `.env`

3. **API errors**
   - Verify your OpenWeatherMap API key is correct
   - Check your internet connection
   - Ensure you haven't exceeded the API rate limit (free tier: 60 calls/minute)

4. **Port already in use**
   - Change the port in `app.py`: `app.run(debug=True, port=5001)`

## Security Notes

- **Never commit your `.env` file** to version control
- Use environment variables for sensitive information
- In production, use a proper secret key for Flask sessions
- Consider using a database instead of in-memory storage for user emails

## Future Enhancements

- [ ] Database integration for storing user preferences
- [ ] Multi-city weather tracking
- [ ] Weather forecast for multiple days
- [ ] Push notifications (browser notifications)
- [ ] Weather history and trends
- [ ] User authentication system
- [ ] Customizable alert preferences

## License

This project is open source and available under the MIT License.

## Acknowledgments

- [OpenWeatherMap](https://openweathermap.org/) for weather data API
- Design inspiration from [Enhancv](https://enhancv.com/)

## Support

For issues, questions, or contributions, please open an issue on the repository.

---

**Made with ❤️ for weather enthusiasts**

