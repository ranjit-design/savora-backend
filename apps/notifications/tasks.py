from celery import shared_task

@shared_task
def send_async_email(subject, template, context, to_email):
    pass
