from django.core.mail import send_mail
from django.conf import settings


def send_forget_password_email(email, token):
    subject = 'Password reset on 127.0.0.1:8000'
    message = f"You're receiving this email because you requested a password reset for your user account at 127.0.0.1:8000\n\nPlease go to the following page and choose a new password:\n\nClick on the link to reset your password http://127.0.0.1:8000/password_change/{token} \n\n Thanks for using our site!\n\nThe 127.0.0.1:8000 team"
    email_from = settings.EMAIL_HOST_USER
    recipient_list = [email]
    send_mail(subject, message, email_from, recipient_list)
    return True
