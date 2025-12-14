"""
Unit tests for email_sender module
"""

import pytest
from email_sender import send_email, send_simple_email, EmailSenderError


def test_send_email_missing_sender_email():
    """Test that EmailSenderError is raised when sender_email is missing"""
    with pytest.raises(EmailSenderError, match="Sender email and password are required"):
        send_email(
            sender_email="",
            sender_password="password",
            recipient_emails=["test@example.com"],
            subject="Test",
            body="Test body"
        )


def test_send_email_missing_sender_password():
    """Test that EmailSenderError is raised when sender_password is missing"""
    with pytest.raises(EmailSenderError, match="Sender email and password are required"):
        send_email(
            sender_email="sender@example.com",
            sender_password="",
            recipient_emails=["test@example.com"],
            subject="Test",
            body="Test body"
        )


def test_send_email_missing_recipients():
    """Test that EmailSenderError is raised when recipient_emails is empty"""
    with pytest.raises(EmailSenderError, match="At least one recipient email is required"):
        send_email(
            sender_email="sender@example.com",
            sender_password="password",
            recipient_emails=[],
            subject="Test",
            body="Test body"
        )


def test_send_email_no_recipients():
    """Test that EmailSenderError is raised when recipient_emails is None"""
    with pytest.raises(EmailSenderError, match="At least one recipient email is required"):
        send_email(
            sender_email="sender@example.com",
            sender_password="password",
            recipient_emails=None,
            subject="Test",
            body="Test body"
        )


def test_email_sender_error_custom_exception():
    """Test that EmailSenderError is a proper exception"""
    error = EmailSenderError("Test error message")
    assert str(error) == "Test error message"
    assert isinstance(error, Exception)


def test_send_simple_email_parameters():
    """Test that send_simple_email accepts correct parameters"""
    # This test will fail on actual sending but validates the function signature
    try:
        send_simple_email(
            sender_email="sender@example.com",
            sender_password="password",
            recipient_email="recipient@example.com",
            subject="Test",
            body="Test body"
        )
    except EmailSenderError:
        # Expected to fail since we don't have real credentials
        pass


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
