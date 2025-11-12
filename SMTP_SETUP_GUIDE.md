# Alternative SMTP Server Configurations

## Option 1: Gmail (Recommended - Most Reliable)

```python
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "ljupcob.design@gmail.com"
SENDER_PASSWORD = "your-16-char-app-password"  # From https://myaccount.google.com/apppasswords
RECIPIENT_EMAIL = "ljupcob.design@gmail.com"
```

**Requirements:**

- 2-Factor Authentication enabled
- App Password generated
- Most reliable option

---

## Option 2: Outlook/Hotmail

```python
SMTP_SERVER = "smtp-mail.outlook.com"
SMTP_PORT = 587
SENDER_EMAIL = "your-email@outlook.com"
SENDER_PASSWORD = "your-outlook-password"
RECIPIENT_EMAIL = "ljupcob.design@gmail.com"
```

**Note:** Regular password works, but less secure

---

## Option 3: Yahoo Mail

```python
SMTP_SERVER = "smtp.mail.yahoo.com"
SMTP_PORT = 587
SENDER_EMAIL = "your-email@yahoo.com"
SENDER_PASSWORD = "your-yahoo-app-password"
RECIPIENT_EMAIL = "ljupcob.design@gmail.com"
```

**Requirements:**

- Generate app password at: https://login.yahoo.com/account/security

---

## Option 4: SendGrid (Free Tier - 100 emails/day)

```python
SMTP_SERVER = "smtp.sendgrid.net"
SMTP_PORT = 587
SENDER_EMAIL = "your-verified-sender@yourdomain.com"
SENDER_PASSWORD = "your-sendgrid-api-key"
RECIPIENT_EMAIL = "ljupcob.design@gmail.com"

# In send_email.py, also change the username:
# smtp.login("apikey", SENDER_PASSWORD)  # Use "apikey" as username
```

**Setup:**

1. Sign up at https://sendgrid.com/
2. Verify your sender email
3. Create an API key
4. Use "apikey" as username and the API key as password

---

## Option 5: Mailgun (Free Tier - 5000 emails/month)

```python
SMTP_SERVER = "smtp.mailgun.org"
SMTP_PORT = 587
SENDER_EMAIL = "postmaster@your-domain.mailgun.org"
SENDER_PASSWORD = "your-mailgun-smtp-password"
RECIPIENT_EMAIL = "ljupcob.design@gmail.com"
```

**Setup:**

1. Sign up at https://www.mailgun.com/
2. Get SMTP credentials from dashboard
3. Verify your domain or use sandbox

---

## Testing Email Configuration

After updating configuration, restart the server:

```bash
# Stop the current server (Ctrl+C)
python send_email.py
```

Then test by submitting the contact form on your website.

---

## Troubleshooting

### Error: "Username and Password not accepted"

- **Gmail:** You're using regular password instead of App Password
- **Solution:** Generate App Password from https://myaccount.google.com/apppasswords

### Error: "SMTP AUTH extension not supported"

- **Issue:** Wrong SMTP server or port
- **Solution:** Double-check SMTP_SERVER and SMTP_PORT

### Error: "Connection refused"

- **Issue:** Firewall blocking port 587
- **Solution:** Try port 465 with SSL, or check firewall settings

### Emails going to spam

- **Issue:** Sender reputation or missing SPF/DKIM records
- **Solutions:**
  - Use a verified domain email
  - Set up SPF/DKIM records for your domain
  - Use a professional email service (SendGrid, Mailgun)

### Rate limiting errors

- **Issue:** Too many emails sent too quickly
- **Solution:** Add delays between submissions or use paid tier

---

## Recommended Solution for Your Case

**For ljupcob.design@gmail.com:**

1. **Best option:** Use Gmail with App Password

   - Most reliable
   - Free
   - No setup needed beyond App Password

2. **Steps:**

   - Enable 2FA: https://myaccount.google.com/security
   - Get App Password: https://myaccount.google.com/apppasswords
   - Update `send_email.py` line 22 with the 16-char password (no spaces)
   - Restart server

3. **Test:** Submit form and check if email arrives

---

## Current Status

Your configuration:

- ✅ SENDER_EMAIL: ljupcob.design@gmail.com
- ❌ SENDER_PASSWORD: Using regular password (needs App Password)
- ✅ RECIPIENT_EMAIL: ljupcob.design@gmail.com
- ✅ SMTP_SERVER: smtp.gmail.com
- ✅ SMTP_PORT: 587

**Next step:** Replace password with Gmail App Password!
