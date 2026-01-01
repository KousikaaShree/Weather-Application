"""
Weather Application - Flask Backend
Provides real-time weather data and email notifications for rain predictions
with user authentication and automatic location detection
"""
from flask import Flask, render_template, request, jsonify, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta
import config
from models import db, User

app = Flask(__name__)
app.config['SECRET_KEY'] = config.SECRET_KEY
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///weather_app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db.init_app(app)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'index'


@login_manager.user_loader
def load_user(user_id):
    """Load user from database"""
    return User.query.get(int(user_id))


def get_weather_data_by_coords(lat, lon):
    """
    Fetch weather data using latitude and longitude
    
    Args:
        lat (float): Latitude
        lon (float): Longitude
        
    Returns:
        dict: Weather data including current conditions and forecast
    """
    try:
        # Get current weather
        current_url = f"{config.WEATHER_API_URL}/weather"
        current_params = {
            'lat': lat,
            'lon': lon,
            'appid': config.WEATHER_API_KEY,
            'units': 'metric'
        }
        current_response = requests.get(current_url, params=current_params, timeout=10)
        current_response.raise_for_status()
        current_data = current_response.json()
        
        # Get forecast
        forecast_url = f"{config.WEATHER_API_URL}/forecast"
        forecast_params = {
            'lat': lat,
            'lon': lon,
            'appid': config.WEATHER_API_KEY,
            'units': 'metric'
        }
        forecast_response = requests.get(forecast_url, params=forecast_params, timeout=10)
        forecast_response.raise_for_status()
        forecast_data = forecast_response.json()
        
        return {
            'current': current_data,
            'forecast': forecast_data,
            'success': True
        }
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            return {'success': False, 'error': 'Location not found.'}
        elif e.response.status_code == 401:
            return {'success': False, 'error': 'Invalid API key. Please check your configuration.'}
        else:
            return {'success': False, 'error': f'API error: {str(e)}'}
    except requests.exceptions.RequestException as e:
        return {'success': False, 'error': f'Network error: {str(e)}'}
    except Exception as e:
        return {'success': False, 'error': f'Unexpected error: {str(e)}'}


def get_weather_data(city_name):
    """
    Fetch current weather and forecast data from OpenWeatherMap API
    
    Args:
        city_name (str): Name of the city
        
    Returns:
        dict: Weather data including current conditions and forecast
    """
    try:
        # Get current weather
        current_url = f"{config.WEATHER_API_URL}/weather"
        current_params = {
            'q': city_name,
            'appid': config.WEATHER_API_KEY,
            'units': 'metric'
        }
        current_response = requests.get(current_url, params=current_params, timeout=10)
        current_response.raise_for_status()
        current_data = current_response.json()
        
        # Get forecast (5-day forecast with 3-hour intervals)
        forecast_url = f"{config.WEATHER_API_URL}/forecast"
        forecast_params = {
            'q': city_name,
            'appid': config.WEATHER_API_KEY,
            'units': 'metric'
        }
        forecast_response = requests.get(forecast_url, params=forecast_params, timeout=10)
        forecast_response.raise_for_status()
        forecast_data = forecast_response.json()
        
        return {
            'current': current_data,
            'forecast': forecast_data,
            'success': True
        }
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            return {'success': False, 'error': 'City not found. Please check the city name.'}
        elif e.response.status_code == 401:
            return {'success': False, 'error': 'Invalid API key. Please check your configuration.'}
        else:
            return {'success': False, 'error': f'API error: {str(e)}'}
    except requests.exceptions.RequestException as e:
        return {'success': False, 'error': f'Network error: {str(e)}'}
    except Exception as e:
        return {'success': False, 'error': f'Unexpected error: {str(e)}'}


def check_rain_prediction_with_dates(forecast_data):
    """
    Check if rain is predicted and return dates when rain is expected
    
    Args:
        forecast_data (dict): Forecast data from OpenWeatherMap API
        
    Returns:
        dict: Contains 'has_rain' (bool) and 'rain_dates' (list of dates)
    """
    try:
        rain_dates = []
        today = datetime.now().date()
        
        # Check forecast list (3-hour intervals)
        for item in forecast_data.get('list', []):
            forecast_date = datetime.fromtimestamp(item['dt']).date()
            forecast_time = datetime.fromtimestamp(item['dt'])
            
            # Check forecasts for next 5 days
            if forecast_date >= today and forecast_date <= today + timedelta(days=5):
                weather_main = item.get('weather', [{}])[0].get('main', '').lower()
                weather_desc = item.get('weather', [{}])[0].get('description', '').lower()
                
                # Check for rain-related conditions
                if 'rain' in weather_main or 'rain' in weather_desc or 'drizzle' in weather_desc:
                    # Format date nicely
                    date_str = forecast_date.strftime('%B %d, %Y')
                    time_str = forecast_time.strftime('%I:%M %p')
                    
                    # Avoid duplicates
                    if date_str not in [rd['date'] for rd in rain_dates]:
                        rain_dates.append({
                            'date': date_str,
                            'time': time_str,
                            'description': item.get('weather', [{}])[0].get('description', '').title()
                        })
        
        return {
            'has_rain': len(rain_dates) > 0,
            'rain_dates': rain_dates
        }
    except Exception as e:
        print(f"Error checking rain prediction: {e}")
        return {'has_rain': False, 'rain_dates': []}


def send_rain_alert_email(email, city_name, rain_dates):
    """
    Send email notification when rain is predicted with specific dates
    
    Args:
        email (str): Recipient email address
        city_name (str): City name for the alert
        rain_dates (list): List of dictionaries with rain date information
        
    Returns:
        dict: Result of email sending operation
    """
    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = config.EMAIL_ADDRESS
        msg['To'] = email
        msg['Subject'] = f'🌧️ Rain Alert for {city_name}'
        
        # Build email body with dates
        body = f"""Hello!\n\n"""
        
        if len(rain_dates) == 1:
            body += f"Rain is expected in {city_name} on {rain_dates[0]['date']} at around {rain_dates[0]['time']}.\n"
            body += f"Weather: {rain_dates[0]['description']}\n\n"
        else:
            body += f"Rain is expected in {city_name} on the following dates:\n\n"
            for rd in rain_dates:
                body += f"• {rd['date']} at {rd['time']} - {rd['description']}\n"
            body += "\n"
        
        body += """Don't forget to carry an umbrella ☔\n\nStay dry!\nWeatherly Team"""
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Connect to SMTP server and send email
        server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT)
        server.starttls()
        server.login(config.EMAIL_ADDRESS, config.EMAIL_PASSWORD)
        text = msg.as_string()
        server.sendmail(config.EMAIL_ADDRESS, email, text)
        server.quit()
        
        return {'success': True, 'message': 'Email sent successfully'}
    except smtplib.SMTPAuthenticationError:
        return {'success': False, 'error': 'Email authentication failed. Please check your credentials.'}
    except Exception as e:
        return {'success': False, 'error': f'Failed to send email: {str(e)}'}


@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')


@app.route('/api/signup', methods=['POST'])
def signup():
    """User registration endpoint"""
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        
        # Validation
        if not username or not email or not password:
            return jsonify({'success': False, 'error': 'All fields are required'}), 400
        
        if len(password) < 6:
            return jsonify({'success': False, 'error': 'Password must be at least 6 characters'}), 400
        
        # Check if user exists
        if User.query.filter_by(username=username).first():
            return jsonify({'success': False, 'error': 'Username already exists'}), 400
        
        if User.query.filter_by(email=email).first():
            return jsonify({'success': False, 'error': 'Email already registered'}), 400
        
        # Create new user
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        # Auto-login user
        login_user(user)
        
        return jsonify({
            'success': True,
            'message': 'Account created successfully',
            'user': user.to_dict()
        })
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': f'Server error: {str(e)}'}), 500


@app.route('/api/login', methods=['POST'])
def login():
    """User login endpoint"""
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        password = data.get('password', '').strip()
        
        if not username or not password:
            return jsonify({'success': False, 'error': 'Username and password are required'}), 400
        
        # Find user
        user = User.query.filter_by(username=username).first()
        
        if not user or not user.check_password(password):
            return jsonify({'success': False, 'error': 'Invalid username or password'}), 401
        
        # Login user
        login_user(user)
        
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'user': user.to_dict()
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': f'Server error: {str(e)}'}), 500


@app.route('/api/logout', methods=['POST'])
@login_required
def logout():
    """User logout endpoint"""
    logout_user()
    return jsonify({'success': True, 'message': 'Logged out successfully'})


@app.route('/api/user', methods=['GET'])
@login_required
def get_user():
    """Get current user information"""
    return jsonify({
        'success': True,
        'user': current_user.to_dict()
    })


@app.route('/api/geolocation', methods=['POST'])
def get_weather_by_location():
    """
    Get weather data using geolocation coordinates
    """
    try:
        data = request.get_json()
        lat = data.get('lat')
        lon = data.get('lon')
        
        if not lat or not lon:
            return jsonify({'success': False, 'error': 'Latitude and longitude are required'}), 400
        
        # Fetch weather data
        weather_result = get_weather_data_by_coords(lat, lon)
        
        if not weather_result.get('success'):
            return jsonify(weather_result), 400
        
        current = weather_result['current']
        forecast = weather_result['forecast']
        
        # Format current weather data
        weather_info = {
            'city': current['name'],
            'country': current['sys']['country'],
            'temperature': round(current['main']['temp']),
            'feels_like': round(current['main']['feels_like']),
            'description': current['weather'][0]['description'].title(),
            'main': current['weather'][0]['main'],
            'humidity': current['main']['humidity'],
            'wind_speed': round(current['wind']['speed'] * 3.6, 1),
            'icon': current['weather'][0]['icon'],
            'lat': lat,
            'lon': lon
        }
        
        # Check for rain prediction with dates
        rain_info = check_rain_prediction_with_dates(forecast)
        weather_info['rain_predicted'] = rain_info['has_rain']
        weather_info['rain_dates'] = rain_info['rain_dates']
        
        # If user is logged in, update their location and check for rain alerts
        email_sent = False
        try:
            if hasattr(current_user, 'is_authenticated') and current_user.is_authenticated:
                # Update user location
                current_user.location_lat = lat
                current_user.location_lon = lon
                current_user.location_city = current['name']
                db.session.commit()
                
                # Check if rain is predicted and user has alerts enabled
                if rain_info['has_rain'] and current_user.rain_alerts_enabled:
                    email_result = send_rain_alert_email(
                        current_user.email,
                        current['name'],
                        rain_info['rain_dates']
                    )
                    email_sent = email_result.get('success', False)
        except Exception as e:
            print(f"Error updating location/sending email: {str(e)}")
            email_sent = False
        
        weather_info['email_sent'] = email_sent
        
        return jsonify({
            'success': True,
            'weather': weather_info
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': f'Server error: {str(e)}'}), 500


@app.route('/api/weather', methods=['POST'])
def get_weather():
    """
    API endpoint to fetch weather data for a city
    """
    try:
        data = request.get_json()
        city_name = data.get('city', '').strip()
        
        if not city_name:
            return jsonify({'success': False, 'error': 'City name is required'}), 400
        
        # Fetch weather data
        weather_result = get_weather_data(city_name)
        
        if not weather_result.get('success'):
            return jsonify(weather_result), 400
        
        current = weather_result['current']
        forecast = weather_result['forecast']
        
        # Format current weather data
        weather_info = {
            'city': current['name'],
            'country': current['sys']['country'],
            'temperature': round(current['main']['temp']),
            'feels_like': round(current['main']['feels_like']),
            'description': current['weather'][0]['description'].title(),
            'main': current['weather'][0]['main'],
            'humidity': current['main']['humidity'],
            'wind_speed': round(current['wind']['speed'] * 3.6, 1),
            'icon': current['weather'][0]['icon']
        }
        
        # Check for rain prediction with dates
        rain_info = check_rain_prediction_with_dates(forecast)
        weather_info['rain_predicted'] = rain_info['has_rain']
        weather_info['rain_dates'] = rain_info['rain_dates']
        
        # If user is logged in and rain is predicted, send email
        email_sent = False
        try:
            if hasattr(current_user, 'is_authenticated') and current_user.is_authenticated:
                if rain_info['has_rain'] and current_user.rain_alerts_enabled:
                    email_result = send_rain_alert_email(
                        current_user.email,
                        current['name'],
                        rain_info['rain_dates']
                    )
                    email_sent = email_result.get('success', False)
        except Exception as e:
            print(f"Error checking/sending email: {str(e)}")
            email_sent = False
        
        weather_info['email_sent'] = email_sent
        
        return jsonify({
            'success': True,
            'weather': weather_info
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': f'Server error: {str(e)}'}), 500


@app.route('/api/check-rain-alerts', methods=['POST'])
@login_required
def check_rain_alerts():
    """
    Check for rain alerts for logged-in user's location
    This can be called periodically to check for rain
    """
    try:
        if not hasattr(current_user, 'location_lat') or not current_user.location_lat or not current_user.location_lon:
            return jsonify({
                'success': False,
                'error': 'Location not set. Please allow location access or search for a city.'
            }), 400
        
        # Fetch weather data for user's location
        weather_result = get_weather_data_by_coords(
            current_user.location_lat,
            current_user.location_lon
        )
        
        if not weather_result.get('success'):
            return jsonify(weather_result), 400
        
        forecast = weather_result['forecast']
        rain_info = check_rain_prediction_with_dates(forecast)
        
        # If rain is predicted and alerts are enabled, send email
        email_sent = False
        try:
            if rain_info['has_rain'] and current_user.rain_alerts_enabled:
                email_result = send_rain_alert_email(
                    current_user.email,
                    current_user.location_city or 'your location',
                    rain_info['rain_dates']
                )
                email_sent = email_result.get('success', False)
        except Exception as e:
            print(f"Error sending rain alert email: {str(e)}")
            email_sent = False
        
        return jsonify({
            'success': True,
            'rain_predicted': rain_info['has_rain'],
            'rain_dates': rain_info['rain_dates'],
            'email_sent': email_sent
        })
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'error': f'Server error: {str(e)}'}), 500


# Initialize database tables
with app.app_context():
    db.create_all()


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
