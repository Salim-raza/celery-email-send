from django.urls import path
from .views import *
urlpatterns = [
    path("send-user-email/", send_mail, name="send-user-email")
]
