"""
Script to create .env file with API key
"""
import os

# Your API key from OpenWeatherMap dashboard
API_KEY = "c468963be15e8e83a535b00f801f3292"

# Create .env file content
env_content = f"""# Weather Application Environment Variables
# Generated automatically

# OpenWeatherMap API Key
WEATHER_API_KEY={API_KEY}

# Email Configuration (Optional - for rain alerts)
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
SECRET_KEY=dev-secret-key-change-in-production
"""

# Write to .env file
env_file = '.env'
try:
    with open(env_file, 'w') as f:
        f.write(env_content)
    print("=" * 60)
    print("✓ .env file created successfully!")
    print("=" * 60)
    print(f"\nAPI Key saved: {API_KEY[:10]}...{API_KEY[-4:]}")
    print("\nNext steps:")
    print("1. Restart your Flask server (stop with Ctrl+C, then run: python app.py)")
    print("2. The API key should now work!")
    print("\nNote: You can optionally configure EMAIL_ADDRESS and EMAIL_PASSWORD")
    print("      for rain alert email notifications.")
    print("=" * 60)
except Exception as e:
    print(f"Error creating .env file: {e}")

