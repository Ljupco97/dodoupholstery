#!/usr/bin/env python3
"""
Test script to check Gmail SMTP authentication
This will help you diagnose email configuration issues
"""

import smtplib
from email.mime.text import MIMEText

print("=" * 60)
print("Gmail SMTP Authentication Test")
print("=" * 60)

# Current configuration from send_email.py
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "ljupcob.design@gmail.com"
SENDER_PASSWORD = "lbdesign19978"

print(f"\nTesting with:")
print(f"  Email: {SENDER_EMAIL}")
print(f"  Server: {SMTP_SERVER}:{SMTP_PORT}")
print(f"  Password length: {len(SENDER_PASSWORD)} characters")
print("\nAttempting connection...")

try:
    # Try to connect and authenticate
    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=10)
    server.set_debuglevel(1)  # Show detailed SMTP conversation
    print("\n✓ Connected to SMTP server")
    
    server.starttls()
    print("✓ TLS encryption enabled")
    
    server.login(SENDER_EMAIL, SENDER_PASSWORD)
    print("\n" + "=" * 60)
    print("✅ SUCCESS! Authentication worked!")
    print("=" * 60)
    print("Your email configuration is correct.")
    print("The contact form should work now.")
    
    server.quit()
    
except smtplib.SMTPAuthenticationError as e:
    print("\n" + "=" * 60)
    print("❌ AUTHENTICATION FAILED")
    print("=" * 60)
    print(f"Error: {e}")
    print("\nThis means Gmail rejected your password.")
    print("\n🔧 SOLUTIONS:")
    print("\n1. You MUST use a Gmail App Password (not your regular password)")
    print("   Current password 'lbdesign19978' appears to be a regular password")
    print("\n2. Steps to get App Password:")
    print("   a) Go to: https://myaccount.google.com/security")
    print("   b) Enable '2-Step Verification' if not already on")
    print("   c) Go to: https://myaccount.google.com/apppasswords")
    print("   d) Generate an App Password for 'Mail'")
    print("   e) Copy the 16-character password (looks like: abcd efgh ijkl mnop)")
    print("   f) Remove spaces and update line 22 in send_email.py")
    print("      SENDER_PASSWORD = 'abcdefghijklmnop'")
    print("\n3. Alternative: Use a different email provider")
    print("   - Outlook.com (works with regular password)")
    print("   - Yahoo (requires app password)")
    print("   - SendGrid (free tier, 100 emails/day)")
    
except smtplib.SMTPConnectError as e:
    print("\n❌ CONNECTION FAILED")
    print(f"Error: {e}")
    print("\nCannot connect to Gmail SMTP server.")
    print("Check your internet connection or firewall settings.")
    
except smtplib.SMTPException as e:
    print("\n❌ SMTP ERROR")
    print(f"Error: {e}")
    
except Exception as e:
    print("\n❌ UNEXPECTED ERROR")
    print(f"Error type: {type(e).__name__}")
    print(f"Error: {e}")

print("\n" + "=" * 60)
