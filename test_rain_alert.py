"""
Test script to manually trigger a rain alert email
This helps test the email functionality even if rain is not predicted
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta
import config

def send_test_rain_alert():
    """Send a test rain alert email"""
    print("=" * 60)
    print("Rain Alert Email Test")
    print("=" * 60)
    
    # Get recipient email
    recipient = input("\nEnter your email address: ").strip()
    city = input("Enter city name (for the alert): ").strip() or "Your Location"
    
    if not recipient:
        print("❌ No email address provided")
        return
    
    # Create test rain dates
    today = datetime.now()
    tomorrow = today + timedelta(days=1)
    
    rain_dates = [
        {
            'date': tomorrow.strftime('%B %d, %Y'),
            'time': '02:00 PM',
            'description': 'Light Rain'
        },
        {
            'date': (tomorrow + timedelta(days=1)).strftime('%B %d, %Y'),
            'time': '10:00 AM',
            'description': 'Moderate Rain'
        }
    ]
    
    try:
        print("\nSending test rain alert email...")
        
        # Create message
        msg = MIMEMultipart()
        msg['From'] = config.EMAIL_ADDRESS
        msg['To'] = recipient
        msg['Subject'] = f'🌧️ Rain Alert for {city}'
        
        # Build email body
        body = f"""Hello!

Rain is expected in {city} on the following dates:

"""
        for rd in rain_dates:
            body += f"• {rd['date']} at {rd['time']} - {rd['description']}\n"
        
        body += """
Don't forget to carry an umbrella ☔

Stay dry!
Weatherly Team
"""
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Connect to SMTP server and send email
        print("Connecting to SMTP server...")
        server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT)
        server.starttls()
        print("Logging in...")
        server.login(config.EMAIL_ADDRESS, config.EMAIL_PASSWORD)
        print("Sending email...")
        text = msg.as_string()
        server.sendmail(config.EMAIL_ADDRESS, recipient, text)
        server.quit()
        
        print("\n" + "=" * 60)
        print("✓ Test rain alert email sent successfully!")
        print("=" * 60)
        print(f"\nPlease check your inbox: {recipient}")
        print("(Also check spam/junk folder if you don't see it)")
        print("\nThis was a TEST email. Real alerts will be sent automatically")
        print("when rain is predicted for your saved location.")
        
    except smtplib.SMTPAuthenticationError as e:
        print("\n" + "=" * 60)
        print("❌ Email Authentication Failed")
        print("=" * 60)
        print("\nYour Gmail App Password might be incorrect.")
        print("\nTo fix this:")
        print("1. Go to: https://myaccount.google.com/apppasswords")
        print("2. Generate a new app password for 'Mail'")
        print("3. Update EMAIL_PASSWORD in your .env file")
        print("4. Restart the server")
        print(f"\nError: {str(e)}")
        
    except Exception as e:
        print("\n" + "=" * 60)
        print("❌ Error sending email")
        print("=" * 60)
        print(f"\nError: {str(e)}")

if __name__ == '__main__':
    send_test_rain_alert()

