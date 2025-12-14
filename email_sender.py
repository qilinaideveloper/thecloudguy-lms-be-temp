"""
Email Sender Module for The Cloud Guy LMS

This module provides functionality to send general text emails.
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List, Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EmailSenderError(Exception):
    """Custom exception for email sending errors"""
    pass


def send_email(
    sender_email: str,
    sender_password: str,
    recipient_emails: List[str],
    subject: str,
    body: str,
    smtp_server: str = "smtp.gmail.com",
    smtp_port: int = 587,
    cc_emails: Optional[List[str]] = None,
    bcc_emails: Optional[List[str]] = None
) -> bool:
    """
    Send a general text email to one or more recipients.
    
    Args:
        sender_email (str): The email address of the sender
        sender_password (str): The password or app-specific password for the sender's email
        recipient_emails (List[str]): List of recipient email addresses
        subject (str): The email subject line
        body (str): The text content of the email
        smtp_server (str, optional): SMTP server address. Defaults to "smtp.gmail.com"
        smtp_port (int, optional): SMTP server port. Defaults to 587
        cc_emails (List[str], optional): List of CC recipient email addresses
        bcc_emails (List[str], optional): List of BCC recipient email addresses
    
    Returns:
        bool: True if email was sent successfully, False otherwise
    
    Raises:
        EmailSenderError: If there's an error sending the email
        
    Example:
        >>> send_email(
        ...     sender_email="sender@example.com",
        ...     sender_password="your_password",
        ...     recipient_emails=["recipient@example.com"],
        ...     subject="Test Email",
        ...     body="This is a test email."
        ... )
        True
    """
    
    # Validate inputs
    if not sender_email or not sender_password:
        raise EmailSenderError("Sender email and password are required")
    
    if not recipient_emails or len(recipient_emails) == 0:
        raise EmailSenderError("At least one recipient email is required")
    
    if not subject:
        logger.warning("Email subject is empty")
    
    if not body:
        logger.warning("Email body is empty")
    
    try:
        # Create message
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = ", ".join(recipient_emails)
        message["Subject"] = subject
        
        # Add CC recipients if provided
        if cc_emails:
            message["Cc"] = ", ".join(cc_emails)
        
        # Attach the email body
        message.attach(MIMEText(body, "plain"))
        
        # Combine all recipients for sending
        all_recipients = recipient_emails.copy()
        if cc_emails:
            all_recipients.extend(cc_emails)
        if bcc_emails:
            all_recipients.extend(bcc_emails)
        
        # Connect to SMTP server and send email
        logger.info(f"Connecting to SMTP server: {smtp_server}:{smtp_port}")
        
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()  # Enable TLS encryption
            logger.info("TLS connection established")
            
            # Login to the email account
            server.login(sender_email, sender_password)
            logger.info(f"Logged in as {sender_email}")
            
            # Send the email
            server.send_message(message)
            logger.info(f"Email sent successfully to {len(all_recipients)} recipient(s)")
        
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        error_msg = f"Authentication failed. Check your email and password: {str(e)}"
        logger.error(error_msg)
        raise EmailSenderError(error_msg)
    
    except smtplib.SMTPException as e:
        error_msg = f"SMTP error occurred: {str(e)}"
        logger.error(error_msg)
        raise EmailSenderError(error_msg)
    
    except Exception as e:
        error_msg = f"Unexpected error sending email: {str(e)}"
        logger.error(error_msg)
        raise EmailSenderError(error_msg)


def send_simple_email(
    sender_email: str,
    sender_password: str,
    recipient_email: str,
    subject: str,
    body: str
) -> bool:
    """
    Simplified function to send an email to a single recipient.
    
    Args:
        sender_email (str): The email address of the sender
        sender_password (str): The password or app-specific password for the sender's email
        recipient_email (str): The recipient email address
        subject (str): The email subject line
        body (str): The text content of the email
    
    Returns:
        bool: True if email was sent successfully, False otherwise
        
    Example:
        >>> send_simple_email(
        ...     sender_email="sender@example.com",
        ...     sender_password="your_password",
        ...     recipient_email="recipient@example.com",
        ...     subject="Test Email",
        ...     body="This is a test email."
        ... )
        True
    """
    return send_email(
        sender_email=sender_email,
        sender_password=sender_password,
        recipient_emails=[recipient_email],
        subject=subject,
        body=body
    )


if __name__ == "__main__":
    # Example usage
    print("Email Sender Module")
    print("=" * 50)
    print("\nThis module provides functions to send text emails.")
    print("\nMain functions:")
    print("  - send_email(): Send emails to multiple recipients with CC/BCC support")
    print("  - send_simple_email(): Send email to a single recipient")
    print("\nExample:")
    print("""
    from email_sender import send_email
    
    send_email(
        sender_email="your_email@example.com",
        sender_password="your_password",
        recipient_emails=["recipient@example.com"],
        subject="Hello",
        body="This is a test email."
    )
    """)
