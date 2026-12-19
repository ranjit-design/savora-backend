from celery import shared_task

@shared_task
def send_reservation_reminder(reservation_id):
    pass
