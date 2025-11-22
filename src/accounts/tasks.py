from celery import shared_task
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_user_mail(email, subject, message):
    try:
        user = User.objects.get(email=email)
        send_mail(
          subject,
          message,
          settings.EMAIL_HOST_USER,
          [user.email],
          fail_silently=False,
        )
    
    except User.DoesNotExist:
        return
      
      
# @shared_task
# def send_user_mail(email, subject, message):
#    try:
#        user = User.objects.get('email')
#        send_mail(
#           subject,
#           message,
#           settings.EMAIL_HOST_USER,
#           [user.email],
#           fail_silently=False,
#         )
#     except User.DoesNotExist:
#         return

