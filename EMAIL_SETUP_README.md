# Dodo Upholstery - Email Backend Setup

This folder contains backend scripts to handle contact form submissions and send emails.

## Available Solutions

You have **3 options** for handling form submissions:

1. **EmailJS (Client-side)** - Already configured in your HTML
2. **Python Flask Backend** - Server-side with Python
3. **PHP Backend** - Server-side with PHP

---

## Option 1: EmailJS (Easiest - No Server Required)

### Setup:

1. Go to [EmailJS.com](https://www.emailjs.com/) and create a free account
2. Create an email service (Gmail, Outlook, etc.)
3. Create an email template with these variables:
   - `{{from_name}}`
   - `{{from_email}}`
   - `{{from_phone}}`
   - `{{message}}`
   - `{{subject}}`
4. Get your credentials:
   - User ID (Public Key)
   - Service ID
   - Template ID
5. Open `DodoDesign.html` and replace these placeholders:
   ```javascript
   const EMAILJS_USER_ID = "REPLACE_WITH_YOUR_USER_ID";
   const EMAILJS_SERVICE_ID = "REPLACE_WITH_YOUR_SERVICE_ID";
   const EMAILJS_TEMPLATE_ID = "REPLACE_WITH_YOUR_TEMPLATE_ID";
   ```

### Pros:

- ✅ No server required
- ✅ Free tier available
- ✅ Easy setup
- ✅ Works with static hosting

### Cons:

- ❌ Exposes API keys in frontend
- ❌ Limited monthly emails on free tier

---

## Option 2: Python Flask Backend (Recommended for Production)

### Requirements:

- Python 3.7 or higher
- pip (Python package manager)

### Setup:

1. **Install Python dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

2. **Configure email settings** in `send_email.py`:

   ```python
   SMTP_SERVER = "smtp.gmail.com"  # Your SMTP server
   SMTP_PORT = 587
   SENDER_EMAIL = "your-email@gmail.com"  # Your email
   SENDER_PASSWORD = "your-app-password"  # App password
   RECIPIENT_EMAIL = "aleksandar.janik34@gmail.com"
   ```

3. **For Gmail:**

   - Enable 2-factor authentication
   - Create App Password: https://myaccount.google.com/apppasswords
   - Use the App Password (NOT your regular password)

4. **Run the server:**

   ```bash
   python send_email.py
   ```

   The server will run on `http://localhost:5000`

5. **Update your HTML** to use this backend (see "Update HTML Form" section below)

### Pros:

- ✅ Secure (credentials on server)
- ✅ No monthly limits
- ✅ Full control
- ✅ Can add custom logic

### Cons:

- ❌ Requires server hosting
- ❌ Needs Python environment

---

## Option 3: PHP Backend (Good for Shared Hosting)

### Requirements:

- PHP 7.0 or higher
- Web server (Apache/Nginx)
- PHP mail() function enabled

### Setup:

1. **Configure email settings** in `send_email.php`:

   ```php
   define('RECIPIENT_EMAIL', 'aleksandar.janik34@gmail.com');
   define('SENDER_EMAIL', 'noreply@dodoupholstery.com');
   ```

2. **Upload to your web server:**

   - Upload `send_email.php` to your server
   - Ensure PHP is enabled
   - Test the endpoint

3. **Update your HTML** to use this backend (see "Update HTML Form" section below)

### Pros:

- ✅ Works on most shared hosting
- ✅ No additional packages needed
- ✅ Secure (server-side)

### Cons:

- ❌ Requires web hosting
- ❌ mail() function may not work on all hosts
- ❌ Some hosts block outgoing emails

---

## Update HTML Form to Use Backend

If you choose Python or PHP backend, update the JavaScript in `DodoDesign.html`:

### For Python Backend:

```javascript
contactForm.addEventListener("submit", async function (e) {
  e.preventDefault();

  const formData = {
    name: document.querySelector('input[data-key-placeholder="contactName"]')
      .value,
    email: document.querySelector('input[data-key-placeholder="contactEmail"]')
      .value,
    phone: document.querySelector('input[data-key-placeholder="contactPhone"]')
      .value,
    message: document.querySelector(
      'textarea[data-key-placeholder="contactMessage"]'
    ).value,
    subject:
      document.getElementById("contactSubject").value || "Website Contact",
  };

  try {
    const response = await fetch("http://localhost:5000/send-email", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(formData),
    });

    const result = await response.json();

    if (result.success) {
      showContactMsg(result.message, false);
      contactForm.reset();
    } else {
      showContactMsg(result.message, true);
    }
  } catch (error) {
    showContactMsg("Failed to send message. Please try again.", true);
  }
});
```

### For PHP Backend:

Replace `http://localhost:5000/send-email` with your PHP file URL:

```javascript
fetch('https://yourdomain.com/send_email.php', {
  // ... rest of the code
```

---

## Testing

### Test EmailJS:

1. Fill out the form on your website
2. Check if email arrives at `aleksandar.janik34@gmail.com`

### Test Python Backend:

1. Run `python send_email.py`
2. Fill out the form
3. Check console for any errors
4. Check email inbox

### Test PHP Backend:

1. Upload `send_email.php` to server
2. Test by sending POST request or using the form
3. Check server error logs if issues occur

---

## Security Best Practices

1. **Never commit passwords to Git**

   - Use environment variables
   - Add `.env` files to `.gitignore`

2. **Enable HTTPS**

   - Use SSL certificate for your domain
   - Ensures encrypted data transmission

3. **Add rate limiting**

   - Prevent spam submissions
   - Limit requests per IP

4. **Validate input**

   - All backends include validation
   - Check for malicious content

5. **Use CAPTCHA** (Optional)
   - Add Google reCAPTCHA to prevent bots
   - Reduces spam significantly

---

## Troubleshooting

### EmailJS not working?

- Check browser console for errors
- Verify API keys are correct
- Check EmailJS dashboard for errors

### Python backend not sending?

- Verify SMTP credentials
- Check if firewall blocks port 587
- Try different SMTP server
- Check Python console for errors

### PHP backend not working?

- Check PHP error logs
- Verify mail() function is enabled
- Contact hosting provider
- Try different SMTP library (PHPMailer)

### Gmail blocking emails?

- Enable "Less secure app access" (if available)
- Use App Password instead
- Check Gmail security settings
- Verify 2FA is enabled

---

## Support

For issues or questions:

- Email: aleksandar.janik34@gmail.com
- Check error logs in browser console
- Check server logs for backend errors

---

## License

This code is provided as-is for the Dodo Upholstery website.
