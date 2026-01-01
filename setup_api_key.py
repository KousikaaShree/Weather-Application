"""
Interactive script to set up your OpenWeatherMap API key
"""
import os

print("=" * 60)
print("OpenWeatherMap API Key Setup")
print("=" * 60)
print("\nTo get your free API key:")
print("1. Visit: https://openweathermap.org/api")
print("2. Click 'Sign Up' (or 'Sign In' if you have an account)")
print("3. After signing up, go to API keys section")
print("4. Copy your API key (it looks like: abc123def456...)")
print("\n" + "=" * 60)

api_key = input("\nEnter your OpenWeatherMap API key: ").strip()

if not api_key:
    print("\n❌ No API key provided. Exiting.")
    exit(1)

# Check if .env file exists
env_file = '.env'
env_content = []

if os.path.exists(env_file):
    # Read existing .env file
    with open(env_file, 'r') as f:
        env_content = f.readlines()
    
    # Update or add WEATHER_API_KEY
    updated = False
    for i, line in enumerate(env_content):
        if line.startswith('WEATHER_API_KEY='):
            env_content[i] = f'WEATHER_API_KEY={api_key}\n'
            updated = True
            break
    
    if not updated:
        env_content.append(f'WEATHER_API_KEY={api_key}\n')
else:
    # Create new .env file
    env_content = [
        f'WEATHER_API_KEY={api_key}\n',
        'EMAIL_ADDRESS=your_email@gmail.com\n',
        'EMAIL_PASSWORD=your_gmail_app_password\n',
        'SECRET_KEY=dev-secret-key-change-in-production\n'
    ]

# Write to .env file
with open(env_file, 'w') as f:
    f.writelines(env_content)

print(f"\n✓ API key saved to .env file")
print("\nNote: You still need to configure:")
print("  - EMAIL_ADDRESS (for rain alerts)")
print("  - EMAIL_PASSWORD (Gmail app password)")
print("  - SECRET_KEY (for Flask sessions)")
print("\nYou can edit the .env file directly to add these.")
print("=" * 60)

