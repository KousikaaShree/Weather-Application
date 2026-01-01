"""
Script to check .env file configuration
"""
import os
from dotenv import load_dotenv

load_dotenv()

print("=" * 60)
print("ENVIRONMENT VARIABLES CHECK")
print("=" * 60)

# Check each required variable
env_vars = {
    'WEATHER_API_KEY': os.getenv('WEATHER_API_KEY'),
    'EMAIL_ADDRESS': os.getenv('EMAIL_ADDRESS'),
    'EMAIL_PASSWORD': os.getenv('EMAIL_PASSWORD'),
    'SECRET_KEY': os.getenv('SECRET_KEY')
}

all_set = True
for key, value in env_vars.items():
    if value and value not in ['your_api_key_here', 'your_email@gmail.com', 'your_app_password_here', 'dev-secret-key-change-in-production']:
        print(f"✓ {key}: Set")
    else:
        print(f"✗ {key}: NOT SET or using default value")
        all_set = False

print("=" * 60)
if all_set:
    print("All environment variables are configured!")
else:
    print("Please configure the missing variables in your .env file")
    print("\nRequired variables:")
    print("  WEATHER_API_KEY=your_openweathermap_api_key")
    print("  EMAIL_ADDRESS=your_email@gmail.com")
    print("  EMAIL_PASSWORD=your_gmail_app_password")
    print("  SECRET_KEY=any-random-secret-key")
print("=" * 60)

