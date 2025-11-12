# 🚀 Quick Start Guide - Contact Form Setup

## ✅ Good News!

Your contact form is now connected to the Python Flask backend! The code is ready to work.

## 🔧 What You Need To Do

### Step 1: Update Email Settings

Open `send_email.py` and update these lines (around line 20-22):

```python
SENDER_EMAIL = "your-email@gmail.com"  # Replace with your Gmail
SENDER_PASSWORD = "your-app-password"  # Replace with Gmail App Password
RECIPIENT_EMAIL = "ljupcobogoevski@gmail.com"  # Already set to your email
```

### Step 2: Get Gmail App Password

1. Go to your Google Account: https://myaccount.google.com/
2. Enable **2-Factor Authentication** (if not already enabled)
3. Go to: https://myaccount.google.com/apppasswords
4. Generate an App Password for "Mail"
5. Copy the 16-character password (it will look like: `xxxx xxxx xxxx xxxx`)
6. Paste it in `send_email.py` as `SENDER_PASSWORD`

### Step 3: Start the Backend Server

**Option A: Double-click the batch file**

- Just double-click `start_backend.bat`
- Leave the window open

**Option B: Use terminal**

```bash
python send_email.py
```

You should see:

```
 * Running on http://127.0.0.1:5000
```

### Step 4: Open Your Website

- Open `DodoDesign.html` in your browser
- Fill out the contact form
- Click "Send Message"
- You should see "Message sent successfully!"

## 🧪 Testing the Form

1. **Make sure the backend is running** (you should see the console window)
2. Open `DodoDesign.html` in Chrome/Firefox
3. Open browser console (F12) to see any errors
4. Fill out the form and submit
5. Check if you receive the email at `ljupcobogoevski@gmail.com`

## ❌ Troubleshooting

### "Unable to connect to server"

- Make sure `start_backend.bat` is running
- Check that you see "Running on http://127.0.0.1:5000"
- The backend must be running while testing

### "Failed to send message"

- Check your Gmail App Password is correct
- Make sure 2FA is enabled on your Google account
- Check the backend console window for error messages

### Form submits but no email arrives

- Check spam/junk folder
- Verify SENDER_EMAIL and SENDER_PASSWORD are correct
- Check backend console for SMTP errors
- Try a different Gmail account

### CORS errors in browser console

- Make sure backend is running on port 5000
- Check that Flask-CORS is installed: `pip install Flask-CORS`

## 📧 Email Format

When someone fills the form, you'll receive:

- **Subject:** "Website Contact Form" (or custom subject from CTA buttons)
- **From:** Your configured sender email
- **Reply-To:** The customer's email (so you can reply directly)
- **Content:**
  - Customer's name
  - Customer's email
  - Customer's phone
  - Their message

## 🌐 For Production (When Going Live)

1. **Deploy the backend:**

   - Use services like Heroku, PythonAnywhere, DigitalOcean
   - Or use a web hosting with Python support

2. **Update the HTML:**

   - Change `http://localhost:5000` to your production URL
   - Example: `https://yourdomain.com/send-email`

3. **Security:**
   - Use environment variables for passwords
   - Enable HTTPS
   - Add rate limiting to prevent spam

## 💡 Alternative: Use PHP Instead

If you prefer PHP (works on most shared hosting):

1. Upload `send_email.php` to your web server
2. Update line 32 in send_email.php with your email
3. Change the fetch URL in DodoDesign.html:
   ```javascript
   fetch('https://yourdomain.com/send_email.php', {
   ```

---

## 🎯 Current Status

✅ HTML form - Ready  
✅ Python backend - Ready (needs email config)  
✅ PHP backend - Ready (alternative option)  
⏳ Email credentials - **You need to add these**  
⏳ Backend running - **You need to start it**

Once you add your Gmail App Password and start the backend, everything will work! 🎉
