#!/usr/bin/env python3
"""
Email Service for Guest Invitations
Sends QR code invitations with event details automatically
"""

import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
from email.mime.base import MIMEBase
from email import encoders
from flask import current_app
import qrcode
import io
import base64

class EmailService:
    def __init__(self):
        self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        self.smtp_port = int(os.getenv('SMTP_PORT', 587))
        self.smtp_username = os.getenv('SMTP_USERNAME', '')
        self.smtp_password = os.getenv('SMTP_PASSWORD', '')
        self.from_email = os.getenv('FROM_EMAIL', self.smtp_username)
    
    def generate_qr_code(self, guest):
        """Generate QR code for guest check-in"""
        # Create QR code with guest information
        qr_data = f"GUEST_ID:{guest.id}|EVENT_ID:{guest.event_id}|NAME:{guest.name}"
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(qr_data)
        qr.make(fit=True)
        
        # Create QR code image
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Save to bytes buffer
        buffer = io.BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        
        return buffer
    
    def send_guest_invitation(self, guest, event, host_name):
        """Send invitation email to guest with QR code"""
        if not guest.email:
            return False, "Guest email is required"
        
        try:
            # Generate QR code
            qr_buffer = self.generate_qr_code(guest)
            
            # Create message
            msg = MIMEMultipart('related')
            msg['Subject'] = f"You're Invited: {event.name}"
            msg['From'] = self.from_email
            msg['To'] = guest.email
            
            # Create HTML body with embedded QR code
            html_body = self.create_invitation_html(guest, event, host_name)
            
            # Add QR code as embedded image
            qr_image = MIMEImage(qr_buffer.getvalue())
            qr_image.add_header('Content-ID', '<qr_code>')
            msg.attach(qr_image)
            
            # Attach HTML body
            msg.attach(MIMEText(html_body, 'html'))
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.smtp_username, self.smtp_password)
                server.send_message(msg)
            
            return True, "Invitation sent successfully"
            
        except Exception as e:
            return False, f"Failed to send invitation: {str(e)}"
    
    def create_invitation_html(self, guest, event, host_name):
        """Create HTML invitation email template"""
        return f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>Event Invitation</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    max-width: 600px;
                    margin: 0 auto;
                    padding: 20px;
                    background-color: #f5f5f5;
                }}
                .header {{
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    padding: 30px;
                    text-align: center;
                    border-radius: 10px 10px 0 0;
                }}
                .content {{
                    background-color: white;
                    padding: 30px;
                    border-radius: 0 0 10px 10px;
                    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                }}
                .event-details {{
                    background-color: #f8f9fa;
                    padding: 20px;
                    border-left: 4px solid #667eea;
                    margin: 20px 0;
                }}
                .qr-section {{
                    text-align: center;
                    margin: 30px 0;
                    padding: 20px;
                    background-color: #e9ecef;
                    border-radius: 10px;
                }}
                .qr-code {{
                    max-width: 200px;
                    height: auto;
                    border: 2px solid #667eea;
                    border-radius: 10px;
                    padding: 10px;
                    background-color: white;
                }}
                .footer {{
                    text-align: center;
                    margin-top: 30px;
                    color: #6c757d;
                    font-size: 14px;
                }}
                .btn {{
                    display: inline-block;
                    padding: 12px 24px;
                    background-color: #667eea;
                    color: white;
                    text-decoration: none;
                    border-radius: 5px;
                    margin: 10px 0;
                }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🎉 You're Invited!</h1>
                <p>Join us for an amazing event</p>
            </div>
            
            <div class="content">
                <h2>Hello {guest.name},</h2>
                <p>You've been invited to <strong>{event.name}</strong> by <strong>{host_name}</strong>!</p>
                
                <div class="event-details">
                    <h3>📅 Event Details</h3>
                    <p><strong>Date:</strong> {event.event_date.strftime('%A, %B %d, %Y')}</p>
                    {f'<p><strong>Time:</strong> {event.event_time.strftime("%I:%M %p")}</p>' if event.event_time else ''}
                    {f'<p><strong>Location:</strong> {event.location}</p>' if event.location else ''}
                    {f'<p><strong>Guest Count:</strong> {guest.guest_count}</p>' if guest.guest_count > 1 else ''}
                    {f'<p><strong>Dietary Requirements:</strong> {guest.dietary_requirements}</p>' if guest.dietary_requirements else ''}
                </div>
                
                <div class="qr-section">
                    <h3>📱 Your Check-in QR Code</h3>
                    <p>Please show this QR code at the event entrance for quick check-in</p>
                    <img src="cid:qr_code" alt="Check-in QR Code" class="qr-code">
                    <p><small>Save this QR code for easy event access</small></p>
                </div>
                
                <div style="text-align: center;">
                    <a href="#" class="btn">View Event Details</a>
                </div>
                
                <p>We look forward to seeing you there!</p>
                <p>Best regards,<br><strong>{host_name}</strong></p>
                
                <div class="footer">
                    <p>This is an automated invitation from the Event Management System</p>
                    <p>If you have any questions, please contact the event organizer</p>
                </div>
            </div>
        </body>
        </html>
        """

# Global email service instance
email_service = EmailService()
