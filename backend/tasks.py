import flask_excel
from celery import shared_task


from mails import send_email


@shared_task(ignore_result=True)
def send_email_task(receiver_email, subject, body):
    send_email(receiver_email, subject, body)

