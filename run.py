"""
Startup script for Weatherly App
Handles dependency installation and app startup
"""
import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("Checking and installing dependencies...")
    packages = [
        'Flask==3.0.0',
        'Flask-Login==0.6.3',
        'Flask-SQLAlchemy==3.1.1',
        'requests==2.31.0',
        'python-dotenv==1.0.0',
        'werkzeug==3.0.1'
    ]
    
    for package in packages:
        try:
            __import__(package.split('==')[0].replace('-', '_').lower())
            print(f"✓ {package.split('==')[0]} already installed")
        except ImportError:
            print(f"Installing {package}...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package, '--quiet'])
            print(f"✓ {package.split('==')[0]} installed")

def main():
    """Main function to run the app"""
    try:
        # Install requirements
        install_requirements()
        
        # Import and run app
        print("\n" + "="*50)
        print("Starting Weatherly Application...")
        print("="*50 + "\n")
        
        from app import app
        from models import db
        
        # Initialize database
        with app.app_context():
            db.create_all()
            print("✓ Database initialized")
        
        print("\n" + "="*50)
        print("Server starting on http://localhost:5000")
        print("Press Ctrl+C to stop the server")
        print("="*50 + "\n")
        
        # Run the app
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except ImportError as e:
        print(f"\n❌ Error: Missing dependency - {e}")
        print("\nTrying to install missing packages...")
        install_requirements()
        print("\nPlease run this script again.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()

