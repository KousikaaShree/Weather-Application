# Weatherly - Update Changelog

## New Features Added

### 1. User Authentication System ✅
- **Login/Signup**: Users can now create accounts and log in
- **Session Management**: Secure user sessions with Flask-Login
- **User Profiles**: Each user has their own profile with location preferences
- **Database Storage**: SQLite database for user data persistence

### 2. Automatic Location Detection ✅
- **Geolocation API**: Browser-based location detection
- **Location Button**: One-click access to current location weather
- **Auto-save Location**: User's location is automatically saved when detected
- **Location-based Alerts**: Rain alerts work automatically for user's location

### 3. Enhanced Rain Alerts with Dates ✅
- **Date-Specific Alerts**: Email notifications now include exact dates and times when rain is expected
- **Multiple Dates**: Shows all upcoming rain dates (up to 5 days)
- **Detailed Information**: Each alert includes date, time, and weather description
- **Automatic Notifications**: Logged-in users receive emails automatically when rain is predicted for their location

### 4. Improved Email Notifications ✅
- **Date Information**: Emails now include specific dates when rain is expected
- **Multiple Dates**: If rain is predicted on multiple days, all dates are listed
- **Better Formatting**: Cleaner, more informative email content
- **Example Email Format**:
  ```
  Rain is expected in [City] on the following dates:
  
  • January 15, 2024 at 02:00 PM - Light Rain
  • January 16, 2024 at 10:00 AM - Moderate Rain
  
  Don't forget to carry an umbrella ☔
  ```

## Technical Changes

### Backend Updates
- Added SQLite database with User model
- Implemented Flask-Login for authentication
- Added geolocation API endpoint (`/api/geolocation`)
- Enhanced rain prediction to return dates
- Updated email function to include date information
- Added user session management

### Frontend Updates
- Added authentication modal (login/signup)
- Added location detection button
- Updated UI to show rain dates
- Added user info display in header
- Improved error handling and user feedback

### Database Schema
```sql
User Table:
- id (Primary Key)
- username (Unique)
- email (Unique)
- password_hash (Encrypted)
- location_lat (Float)
- location_lon (Float)
- location_city (String)
- rain_alerts_enabled (Boolean)
- created_at (DateTime)
```

## How to Use New Features

### 1. User Registration/Login
1. Click "login or sign up" button on the homepage
2. Choose between Login or Sign Up tab
3. Fill in your credentials:
   - **Sign Up**: Username, Email, Password (min 6 characters)
   - **Login**: Username, Password
4. After login, your username will appear in the header

### 2. Automatic Location Detection
1. Click the location button (📍) next to the search bar
2. Allow location access when prompted by browser
3. Weather for your current location will be displayed automatically
4. Your location is saved for future rain alerts

### 3. Rain Alerts with Dates
- When rain is predicted, you'll see:
  - A rain alert badge on the weather card
  - Specific dates and times when rain is expected
  - Weather description for each rain event
- If you're logged in and have location set:
  - You'll automatically receive email notifications
  - Emails include all rain dates and times
  - Alerts are sent when rain is first detected

### 4. Automatic Rain Checking
- Logged-in users with saved locations:
  - System checks for rain every 30 minutes
  - Sends email automatically if rain is predicted
  - No manual action required

## Configuration

### Environment Variables (.env file)
Make sure your `.env` file has these variables configured:

```env
WEATHER_API_KEY=your_openweathermap_api_key_here
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password_here
SECRET_KEY=your-secret-key-here
```

### Database
The database (`weather_app.db`) is created automatically on first run.
No manual setup required!

## API Endpoints

### New Endpoints
- `POST /api/signup` - User registration
- `POST /api/login` - User login
- `POST /api/logout` - User logout
- `GET /api/user` - Get current user info
- `POST /api/geolocation` - Get weather by coordinates
- `POST /api/check-rain-alerts` - Check for rain alerts (logged-in users)

### Updated Endpoints
- `POST /api/weather` - Now includes rain dates and user-aware alerts

## Migration Notes

### For Existing Users
- Old email registration system has been replaced with user accounts
- Users need to create an account to receive rain alerts
- Location-based alerts require login

### For Developers
- Database migrations: Database is created automatically
- No data migration needed (fresh start)
- All user data is stored in SQLite database

## Troubleshooting

### Location Not Working
- Make sure you've allowed location access in your browser
- HTTPS is required for geolocation (localhost works for development)
- Check browser console for geolocation errors

### Email Not Sending
- Verify Gmail app password is correct
- Check that user is logged in
- Ensure location is set for automatic alerts
- Check email configuration in `.env` file

### Authentication Issues
- Clear browser cookies if login fails
- Make sure database file (`weather_app.db`) exists
- Check that Flask-Login is properly installed

## Next Steps

1. **Configure .env file** with your API keys
2. **Run the application**: `python app.py`
3. **Create an account** and log in
4. **Allow location access** to enable automatic alerts
5. **Enjoy automatic rain notifications!**

---

**Note**: The application now requires user authentication for automatic location-based rain alerts. You can still search for weather without logging in, but alerts require an account.

