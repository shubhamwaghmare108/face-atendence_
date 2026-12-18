import smtplib
from email.message import EmailMessage
from datetime import datetime
from config.mail_config import (
    EMAIL_ADDRESS,
    EMAIL_PASSWORD,
    HR_EMAIL,
    SMTP_SERVER,
    SMTP_PORT
)
from utils.logger import logging
def send_attendance_email(emp_name, action, check_time=None):
    """
    Sends attendance email notification to HR.
    :param emp_name: Employee name
    :param action: 'Check-In' or 'Check-Out'
    :param check_time: datetime object (optional)
    """

    try:
        if not check_time:
            check_time = datetime.now()

        formatted_time = check_time.strftime("%d-%m-%Y %H:%M:%S")

        msg = EmailMessage()
        msg["Subject"] = f"Attendance Alert - {emp_name}"
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = HR_EMAIL

        # Plain text fallback
        msg.set_content(f"""
Attendance Alert

Employee: {emp_name}
Action: {action}
Time: {formatted_time}

System: AI Face Attendance
        """)

        # HTML Version
        msg.add_alternative(f"""
        <html>
            <body style="font-family: Arial;">
                <h2 style="color: #2E86C1;">Attendance Alert</h2>
                <p><strong>Employee:</strong> {emp_name}</p>
                <p><strong>Action:</strong> {action}</p>
                <p><strong>Time:</strong> {formatted_time}</p>
                <hr>
                <small>AI Face Recognition Attendance System</small>
            </body>
        </html>
        """, subtype="html")

        # Secure SMTP connection
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as server:
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)

        logging.info("Email sent successfully.")

    except Exception as e:
        print(f"Email sending failed: {e}")
