# 📧 Email Setup Guide for Guest Invitations

This guide helps you configure email services to automatically send guest invitations with QR codes.

## 📋 What You'll Need

1. **Gmail Account** (recommended for free use)
2. **App Password** (not your regular password)
3. **Environment variables configured**

## 🔧 Step 1: Enable Gmail App Passwords

1. Go to your Google Account: https://myaccount.google.com/
2. Enable **2-Step Verification** (if not already enabled)
3. Go to **Security** → **App passwords**
4. Generate a new app password:
   - Select app: **Mail**
   - Select device: **Other (Custom name)**
   - Name it: "Event Management System"
5. Copy the 16-character password (save it securely!)

## 🔧 Step 2: Configure Environment Variables

Update your `.env` file with your email settings:

```bash
# Email Configuration for Guest Invitations
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your_gmail_address@gmail.com
SMTP_PASSWORD=your_16_character_app_password
FROM_EMAIL=your_gmail_address@gmail.com
```

**Important:**
- Use your **App Password**, NOT your regular Gmail password
- The app password is 16 characters with spaces (include spaces)
- Example: `abcd efgh ijkl mnop`

## 🔧 Step 3: Test Email Configuration

1. Restart your application after updating `.env`
2. Create a new guest with an email address
3. Check if the invitation email is received
4. Verify the QR code appears correctly in the email

## 📧 What the Email Contains

Each invitation email includes:

- ✅ **Personalized greeting** with guest's name
- ✅ **Event details** (name, date, time, location)
- ✅ **Host information** (who invited them)
- ✅ **QR code** for easy check-in
- ✅ **Guest count** and dietary requirements
- ✅ **Professional HTML design**

## 🛠️ Troubleshooting

### Common Issues:

**1. "Authentication failed" error**
- Ensure you're using an **App Password**, not your regular password
- Check that 2-Step Verification is enabled
- Verify email address is correct

**2. "Connection timed out" error**
- Check internet connection
- Verify SMTP settings (server: smtp.gmail.com, port: 587)
- Try different network if using corporate firewall

**3. Email not received**
- Check spam/junk folder
- Verify recipient email address is correct
- Check Gmail "Sent" folder to see if email was sent

**4. QR code not showing**
- Ensure qrcode library is installed: `pip install qrcode[pil]`
- Check email client supports HTML images
- Try viewing email in web browser

## 🔄 Alternative Email Providers

If you prefer not to use Gmail:

### Outlook/Hotmail:
```bash
SMTP_SERVER=smtp-mail.outlook.com
SMTP_PORT=587
```

### Yahoo Mail:
```bash
SMTP_SERVER=smtp.mail.yahoo.com
SMTP_PORT=587
```

## 📊 Email Features

- **Automatic sending** when guests are created
- **Professional HTML templates** with embedded QR codes
- **Error handling** with user-friendly messages
- **Fallback behavior** if email fails (guest still created)
- **Personalized content** with host name and event details

## 🎯 Best Practices

1. **Use a dedicated email** for event invitations
2. **Keep app passwords secure** - don't share them
3. **Test with different email providers** to ensure compatibility
4. **Monitor email deliverability** and spam rates
5. **Update app passwords periodically** for security

## 🚀 Ready to Use!

Once configured, the system will automatically send beautiful invitation emails whenever you add new guests to your events. No manual QR code downloading or sending required! 🎉
