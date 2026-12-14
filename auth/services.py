import secrets

from flask import current_app, url_for
from flask_mailman import EmailMessage, Mail
from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer
from extensions import db


def _serializer(salt):
    return URLSafeTimedSerializer(current_app.config["SECRET_KEY"], salt=salt)


def make_token(salt, **payload):
    serializer = URLSafeTimedSerializer(current_app.config["SECRET_KEY"], salt=salt)
    return serializer.dumps(payload)


def read_token(token, salt, max_age):
    try:
        return _serializer(salt).loads(token, max_age=max_age)
    except (BadSignature, SignatureExpired):
        return None


def send_email(subject, body, recipient):
    EmailMessage(subject, body, to=[recipient]).send()


def send_verification_email(user):
    token = _serializer("verify-email").dumps(
        {"user_id": user.id, "email": user.email}
    )
    link = url_for("auth.VerifyEmail", token=token, _external=True)
    send_email(
        "Verify your email",
        f"Hello {user.fullname},\n\nVerify your email address using this link (valid for 24 hours):\n{link}",
        user.email,
    )


def send_password_reset_email(user):
    user.reset_token = secrets.token_urlsafe(32)
    db.session.commit()
    token = _serializer("reset-password").dumps(
        {"user_id": user.id, "reset_token": user.reset_token}
    )
    link = url_for("auth.ResetPassword", token=token, _external=True)
    send_email(
        "Reset your password",
        f"Hello {user.fullname},\n\nUse this link to reset your password (valid for 30 minutes):\n{link}\n\nIf you did not request this, ignore this email.",
        user.email,
    )