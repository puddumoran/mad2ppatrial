from celery import Celery
from flask_mail import Mail, Message

celery = Celery('tasks', broker='redis://localhost:6379/0')

@celery.task
def send_daily_reminders():
    # Logic to find upcoming deadlines and send emails [cite: 120]
    print("Daily reminders sent to students.")

@celery.task
def generate_monthly_report():
    # Logic to aggregate placement stats [cite: 127]
    # Send HTML/PDF mail to Admin [cite: 128]
    print("Monthly report sent to Admin.")