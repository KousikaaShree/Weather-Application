"""
Test script to verify email sending functionality
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import config

def test_email_sending():
    """Test sending an email"""
    print("=" * 60)
    print("Email Configuration Test")
    print("=" * 60)
    
    # Check configuration
    print(f"\nEmail Address: {config.EMAIL_ADDRESS}")
    print(f"SMTP Server: {config.SMTP_SERVER}:{config.SMTP_PORT}")
    print(f"Password: {'*' * len(config.EMAIL_PASSWORD) if config.EMAIL_PASSWORD else 'NOT SET'}")
    
    # Get recipient email
    recipient = input("\nEnter your email address to receive test email: ").strip()
    
    if not recipient:
        print("❌ No email address provided")
        return
    
    try:
        print("\nSending test email...")
        
        # Create message
        msg = MIMEMultipart()
        msg['From'] = config.EMAIL_ADDRESS
        msg['To'] = recipient
        msg['Subject'] = '🌧️ Weatherly - Test Email'
        
        body = """Hello!

This is a test email from Weatherly to verify that email notifications are working.

If you received this email, your email configuration is correct! ✅

You will now receive rain alerts automatically when rain is predicted for your location.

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
        print("✓ Test email sent successfully!")
        print("=" * 60)
        print(f"\nPlease check your inbox: {recipient}")
        print("(Also check spam/junk folder if you don't see it)")
        
    except smtplib.SMTPAuthenticationError as e:
        print("\n" + "=" * 60)
        print("❌ Email Authentication Failed")
        print("=" * 60)
        print("\nPossible issues:")
        print("1. Gmail App Password is incorrect")
        print("2. 2-Step Verification is not enabled on your Google account")
        print("3. App Password was not generated correctly")
        print("\nHow to fix:")
        print("1. Go to: https://myaccount.google.com/security")
        print("2. Enable 2-Step Verification (if not already enabled)")
        print("3. Go to App Passwords: https://myaccount.google.com/apppasswords")
        print("4. Generate a new app password for 'Mail'")
        print("5. Update EMAIL_PASSWORD in your .env file")
        print(f"\nError details: {str(e)}")
        
    except Exception as e:
        print("\n" + "=" * 60)
        print("❌ Error sending email")
        print("=" * 60)
        print(f"\nError: {str(e)}")
        print("\nPossible issues:")
        print("- Check your internet connection")
        print("- Verify SMTP settings are correct")
        print("- Make sure EMAIL_ADDRESS and EMAIL_PASSWORD are set correctly")

if __name__ == '__main__':
    test_email_sending()

