@echo off
echo ========================================
echo Weatherly - Starting Application
echo ========================================
echo.

echo Installing dependencies...
python -m pip install Flask==3.0.0 Flask-Login==0.6.3 Flask-SQLAlchemy==3.1.1 requests==2.31.0 python-dotenv==1.0.0 werkzeug==3.0.1 --quiet

echo.
echo Initializing database...
python -c "from app import app; from models import db; app.app_context().push(); db.create_all(); print('Database ready')"

echo.
echo ========================================
echo Starting server on http://localhost:5000
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python app.py

pause

