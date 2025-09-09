from flask_mail import Message
from flask import current_app
from ...extensions import mail


def send_email(to, subject, body, html=False):
    try:
        msg = Message(subject=subject,
                      sender=current_app.config['MAIL_DEFAULT_SENDER'],
                      recipients=[to])

        if html:
            msg.html = body
        else:
            msg.body = body

        mail.send(msg)
        return True

    except Exception as e:
        current_app.logger.error(f"Failed to send email to {to}: {e}")
        return False