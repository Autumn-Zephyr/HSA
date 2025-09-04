from celery import Celery
from celery.schedules import crontab
from flask import current_app as app
from models import db, REQUESTS, PROFESSIONALS, CUSTOMERS
from mails import send_email
from datetime import datetime, timedelta
from celery import shared_task
from celery.contrib.abortable import AbortableTask
from tasks import send_email_task


celery_app = app.extensions["celery"]

@celery_app.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    print("setup_periodic_tasks")
    sender.add_periodic_task(
        crontab(hour=21, minute=10),
        send_email_reminder.s(),
        name="daily_email_reminder",
    )

    # sender.add_periodic_task(10.0, test.s("hello celery"))

    sender.add_periodic_task(
        crontab(hour=21, minute=10, day_of_month='30'),
        monthly_report_generator.s(),    
        name="monthly_report_generator",
    )



@shared_task(bind=True, base=AbortableTask, ignore_result=False)
def send_email_reminder():

    with app.app_context():
        accepted_requests = REQUESTS.query.filter(
            REQUESTS.acceptance == "Accepted"
        ).all()

        subject = "Reminder: Important Task Due!"
        # body = {"Body": "This is a friendly reminder to complete your important tasks."}
        body = {}
        print("send_email_remainder 1")

        for request in accepted_requests:
            if request.professional_username not in body:
                body[request.professional_username] = f"You have a pending work at the address {request.customers.address} for service {request.service_name} which is requested on {request.request_date}.\n "
            else:
                body[request.professional_username] += f"You have a pending work at the address {request.customers.address} for service {request.service_name} which is requested on {request.request_date}.\n "

        recipients = [
            (request.professionals.email, request.professional_username) for request in REQUESTS.query.join(PROFESSIONALS)
            .filter(REQUESTS.acceptance == "Accepted").all()
            if request.professionals.email
        ]

        print("send_email_remainder 2")

        send_email_task(recipients, subject, body)





@shared_task(bind=True, base=AbortableTask, ignore_result=False)
def monthly_report_generator():
    
    with app.app_context():
        one_month_ago = datetime.utcnow() - timedelta(days=30)
        completed_requests = REQUESTS.query.filter(
            REQUESTS.completion_date >= one_month_ago,
            REQUESTS.acceptance == "Completed"
        ).all()
        
        all_reports = {}


        for request in completed_requests:
            if request.customer_username not in all_reports:
                all_reports[request.customer_username] = f"Monthly Report for Customers:\n\n Customer: {request.customer_username}\n Service: {request.service_name}\n Professional: {request.professional_username}\n Completion Date: {request.completion_date}\n Rating: {request.rating}\n Feedback: {request.feedback}\n "
                
            else:
                all_reports[request.customer_username] += f"\n Customer: {request.customer_username}\n Service: {request.service_name}\n Professional: {request.professional_username}\n Completion Date: {request.completion_date}\n Rating: {request.rating}\n Feedback: {request.feedback}\n "
        
        recipients = [
            (request.customers.email, request.customer_username) for request in REQUESTS.query.join(CUSTOMERS)
            .filter(REQUESTS.acceptance == "Completed").all()
            if request.customers.email
        ]

        for email, username in recipients:
            with open(f"{username}_monthly_report.txt", "w") as report_file:
                report_file.write(all_reports[username])

        
        print("Customer monthly report generated successfully!")

        send_email_task(recipients, "Customer Monthly Report", all_reports)


# setup_periodic_tasks()

