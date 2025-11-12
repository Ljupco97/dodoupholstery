#!/usr/bin/env python3
"""
Flask backend for Dodo Upholstery contact form
Handles form submissions and sends emails
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for cross-origin requests

# Email configuration - use environment variables to avoid committing secrets
# Set these environment variables in your system or your hosting provider:
#  - SENDER_EMAIL
#  - SENDER_PASSWORD
#  - SMTP_SERVER (defaults to smtp-mail.outlook.com)
#  - SMTP_PORT (defaults to 587)
#  - RECIPIENT_EMAIL

SMTP_SERVER = os.environ.get('SMTP_SERVER', 'smtp-mail.outlook.com')
SMTP_PORT = int(os.environ.get('SMTP_PORT', '587'))
SENDER_EMAIL = os.environ.get('SENDER_EMAIL', 'your-email@outlook.com')
SENDER_PASSWORD = os.environ.get('SENDER_PASSWORD', '')
RECIPIENT_EMAIL = os.environ.get('RECIPIENT_EMAIL', 'ljupcob.design@gmail.com')

# IMPORTANT: Do NOT hard-code credentials in this file. If you committed credentials
# previously, rotate them immediately and remove them from the git history (see README).

@app.route('/send-email', methods=['POST'])
def send_email():
    """Handle contact form submission"""
    try:
        # Get form data
        data = request.get_json()
        
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        phone = data.get('phone', '').strip()
        message = data.get('message', '').strip()
        subject = data.get('subject', 'Website Contact Form')
        
        # Validate required fields
        if not all([name, email, message]):
            return jsonify({
                'success': False,
                'message': 'Please fill in all required fields'
            }), 400
        
        # Create email message
        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = SENDER_EMAIL
        msg['To'] = RECIPIENT_EMAIL
        msg['Reply-To'] = email
        
        # Create email body
        text_body = f"""
New Contact Form Submission - Dodo Upholstery

Name: {name}
Email: {email}
Phone: {phone if phone else 'Not provided'}

Message:
{message}

---
Submitted: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        """
        
        html_body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #ddd; border-radius: 10px;">
                    <h2 style="color: #2563eb; border-bottom: 2px solid #2563eb; padding-bottom: 10px;">
                        New Contact Form Submission - Dodo Upholstery
                    </h2>
                    
                    <div style="margin: 20px 0;">
                        <p><strong>Name:</strong> {name}</p>
                        <p><strong>Email:</strong> <a href="mailto:{email}">{email}</a></p>
                        <p><strong>Phone:</strong> {phone if phone else 'Not provided'}</p>
                    </div>
                    
                    <div style="background-color: #f3f4f6; padding: 15px; border-radius: 5px; margin: 20px 0;">
                        <p><strong>Message:</strong></p>
                        <p style="white-space: pre-wrap;">{message}</p>
                    </div>
                    
                    <p style="color: #666; font-size: 12px; margin-top: 30px; border-top: 1px solid #ddd; padding-top: 10px;">
                        Submitted: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
                    </p>
                </div>
            </body>
        </html>
        """
        
        # Attach both plain text and HTML versions
        part1 = MIMEText(text_body, 'plain')
        part2 = MIMEText(html_body, 'html')
        msg.attach(part1)
        msg.attach(part2)
        
        # Send email
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
        
        return jsonify({
            'success': True,
            'message': 'Message sent successfully! We will get back to you soon.'
        }), 200
        
    except smtplib.SMTPAuthenticationError as auth_error:
        error_msg = str(auth_error)
        print(f"SMTP Authentication Error: {error_msg}")
        print(f"Using email: {SENDER_EMAIL}")
        print("Common fixes:")
        print("1. Enable 2FA on your Google account")
        print("2. Generate App Password: https://myaccount.google.com/apppasswords")
        print("3. Use the 16-character App Password (remove spaces)")
        print("4. Make sure 'Less secure app access' is OFF (use App Password instead)")
        return jsonify({
            'success': False,
            'message': 'Email authentication failed. Gmail requires an App Password. See console for details.'
        }), 500
        
    except Exception as e:
        error_msg = str(e)
        print(f"Error sending email: {error_msg}")
        print(f"Error type: {type(e).__name__}")
        return jsonify({
            'success': False,
            'message': f'Failed to send message: {error_msg}'
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'message': 'Email service is running'}), 200

if __name__ == '__main__':
    print("=" * 50)
    print("Dodo Upholstery Email Service Starting...")
    print("=" * 50)
    print("\nIMPORTANT: Update email configuration before running!")
    print("1. Set SENDER_EMAIL to your email address")
    print("2. Set SENDER_PASSWORD to your app password")
    print("3. Set RECIPIENT_EMAIL to where you want to receive emails")
    print("\nFor Gmail:")
    print("- Enable 2-factor authentication")
    print("- Create an App Password: https://myaccount.google.com/apppasswords")
    print("=" * 50)
    
    # Run the Flask app
    app.run(host='0.0.0.0', port=5000, debug=True)
