# Quick Fix: Use Outlook Instead of Gmail

If you don't want to deal with Gmail App Passwords, you can use Outlook.com instead.
Outlook allows regular passwords for SMTP (no app password needed).

## Steps:

1. Create a free Outlook email at: https://outlook.com (if you don't have one)

2. Update send_email.py lines 18-23:

```python
# Email configuration - Outlook version
SMTP_SERVER = "smtp-mail.outlook.com"
SMTP_PORT = 587
SENDER_EMAIL = "your-email@outlook.com"  # Your Outlook email
SENDER_PASSWORD = "your-outlook-password"  # Regular password works!
RECIPIENT_EMAIL = "ljupcob.design@gmail.com"  # Still receive at Gmail
```

3. Save and restart the server

4. Test the form - it should work immediately!

## Why Outlook is Easier:

- ✅ Works with regular password (no app password needed)
- ✅ No 2FA required
- ✅ Free and reliable
- ✅ Same functionality as Gmail

## Still Prefer Gmail?

Then you MUST get an App Password:

1. Enable 2FA: https://myaccount.google.com/security
2. Get App Password: https://myaccount.google.com/apppasswords
3. Use the 16-char password in send_email.py

---

Choose whichever option is easier for you!
