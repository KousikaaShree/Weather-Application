"""
Script to check for common errors in the application
"""
import sys
import traceback

print("=" * 60)
print("Checking for Common Errors")
print("=" * 60)

errors_found = []

# Check 1: Import errors
print("\n1. Checking imports...")
try:
    from flask import Flask
    from flask_login import LoginManager, current_user
    from flask_sqlalchemy import SQLAlchemy
    import requests
    import config
    print("   ✓ All imports successful")
except ImportError as e:
    errors_found.append(f"Import error: {str(e)}")
    print(f"   ✗ Import error: {str(e)}")

# Check 2: Config errors
print("\n2. Checking configuration...")
try:
    import config
    if config.WEATHER_API_KEY == 'your_api_key_here':
        errors_found.append("WEATHER_API_KEY not configured")
        print("   ✗ WEATHER_API_KEY not configured")
    else:
        print("   ✓ WEATHER_API_KEY configured")
    
    if config.EMAIL_ADDRESS == 'your_email@gmail.com':
        print("   ⚠ EMAIL_ADDRESS not configured (optional)")
    else:
        print("   ✓ EMAIL_ADDRESS configured")
except Exception as e:
    errors_found.append(f"Config error: {str(e)}")
    print(f"   ✗ Config error: {str(e)}")

# Check 3: Database errors
print("\n3. Checking database...")
try:
    from app import app, db
    with app.app_context():
        db.create_all()
    print("   ✓ Database connection successful")
except Exception as e:
    errors_found.append(f"Database error: {str(e)}")
    print(f"   ✗ Database error: {str(e)}")
    traceback.print_exc()

# Check 4: App initialization
print("\n4. Checking app initialization...")
try:
    from app import app
    print("   ✓ App initialized successfully")
except Exception as e:
    errors_found.append(f"App initialization error: {str(e)}")
    print(f"   ✗ App initialization error: {str(e)}")
    traceback.print_exc()

# Summary
print("\n" + "=" * 60)
if errors_found:
    print("❌ ERRORS FOUND:")
    for i, error in enumerate(errors_found, 1):
        print(f"   {i}. {error}")
    print("\nPlease fix these errors before running the application.")
else:
    print("✓ No errors found! Application should run correctly.")
print("=" * 60)

if errors_found:
    sys.exit(1)

